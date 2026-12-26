//---------------------------------------------------------------------
//
// QR Code Generator for JavaScript
//
// Copyright (c) 2009 Kazuhiko Arase
//
// URL: http://www.d-project.com/
//
// Licensed under the MIT license:
//  http://www.opensource.org/licenses/mit-license.php
//
// The word 'QR Code' is registered trademark of
// DENSO WAVE INCORPORATED
//  http://www.denso-wave.com/qrcode/faqpatent-e.html
//
//---------------------------------------------------------------------

var qrcode = function() {

  //---------------------------------------------------------------------
  // qrcode
  //---------------------------------------------------------------------

  /**
   * qrcode
   * @param typeNumber 1 to 40
   * @param errorCorrectionLevel 'L','M','Q','H'
   */
  var qrcode = function(typeNumber, errorCorrectionLevel) {

    var PAD0 = 0xEC;
    var PAD1 = 0x11;

    var _typeNumber = typeNumber;
    var _errorCorrectionLevel = QRErrorCorrectionLevel[errorCorrectionLevel];
    var _modules = null;
    var _moduleCount = 0;
    var _dataCache = null;
    var _dataList = [];

    var _this = {};

    var makeImpl = function(test, maskPattern) {

      _moduleCount = _typeNumber * 4 + 17;
      _modules = function(moduleCount) {
        var modules = new Array(moduleCount);
        for (var row = 0; row < moduleCount; row += 1) {
          modules[row] = new Array(moduleCount);
          for (var col = 0; col < moduleCount; col += 1) {
            modules[row][col] = null;
          }
        }
        return modules;
      }(_moduleCount);

      setupPositionProbePattern(0, 0);
      setupPositionProbePattern(_moduleCount - 7, 0);
      setupPositionProbePattern(0, _moduleCount - 7);
      setupPositionAdjustPattern();
      setupTimingPattern();
      setupTypeInfo(test, maskPattern);

      if (_typeNumber >= 7) {
        setupTypeNumber(test);
      }

      if (_dataCache == null) {
        _dataCache = createData(_typeNumber, _errorCorrectionLevel, _dataList);
      }

      mapData(_dataCache, maskPattern);
    };

    var setupPositionProbePattern = function(row, col) {

      for (var r = -1; r <= 7; r += 1) {

        if (row + r <= -1 || _moduleCount <= row + r) continue;

        for (var c = -1; c <= 7; c += 1) {

          if (col + c <= -1 || _moduleCount <= col + c) continue;

          if ( (0 <= r && r <= 6 && (c == 0 || c == 6) )
              || (0 <= c && c <= 6 && (r == 0 || r == 6) )
              || (2 <= r && r <= 4 && 2 <= c && c <= 4) ) {
            _modules[row + r][col + c] = true;
          } else {
            _modules[row + r][col + c] = false;
          }
        }
      }
    };

    var getBestMaskPattern = function() {

      var minLostPoint = 0;
      var pattern = 0;

      for (var i = 0; i < 8; i += 1) {

        makeImpl(true, i);

        var lostPoint = QRUtil.getLostPoint(_this);

        if (i == 0 || minLostPoint > lostPoint) {
          minLostPoint = lostPoint;
          pattern = i;
        }
      }

      return pattern;
    };

    var setupTimingPattern = function() {

      for (var r = 8; r < _moduleCount - 8; r += 1) {
        if (_modules[r][6] != null) {
          continue;
        }
        _modules[r][6] = (r % 2 == 0);
      }

      for (var c = 8; c < _moduleCount - 8; c += 1) {
        if (_modules[6][c] != null) {
          continue;
        }
        _modules[6][c] = (c % 2 == 0);
      }
    };

    var setupPositionAdjustPattern = function() {

      var pos = QRUtil.getPatternPosition(_typeNumber);

      for (var i = 0; i < pos.length; i += 1) {

        for (var j = 0; j < pos.length; j += 1) {

          var row = pos[i];
          var col = pos[j];

          if (_modules[row][col] != null) {
            continue;
          }

          for (var r = -2; r <= 2; r += 1) {

            for (var c = -2; c <= 2; c += 1) {

              if (r == -2 || r == 2 || c == -2 || c == 2
                  || (r == 0 && c == 0) ) {
                _modules[row + r][col + c] = true;
              } else {
                _modules[row + r][col + c] = false;
              }
            }
          }
        }
      }
    };

    var setupTypeNumber = function(test) {

      var bits = QRUtil.getBCHTypeNumber(_typeNumber);

      for (var i = 0; i < 18; i += 1) {
        var mod = (!test && ( (bits >> i) & 1) == 1);
        _modules[Math.floor(i / 3)][i % 3 + _moduleCount - 8 - 3] = mod;
      }

      for (var i = 0; i < 18; i += 1) {
        var mod = (!test && ( (bits >> i) & 1) == 1);
        _modules[i % 3 + _moduleCount - 8 - 3][Math.floor(i / 3)] = mod;
      }
    };

    var setupTypeInfo = function(test, maskPattern) {

      var data = (_errorCorrectionLevel << 3) | maskPattern;
      var bits = QRUtil.getBCHTypeInfo(data);

      // vertical
      for (var i = 0; i < 15; i += 1) {

        var mod = (!test && ( (bits >> i) & 1) == 1);

        if (i < 6) {
          _modules[i][8] = mod;
        } else if (i < 8) {
          _modules[i + 1][8] = mod;
        } else {
          _modules[_moduleCount - 15 + i][8] = mod;
        }
      }

      // horizontal
      for (var i = 0; i < 15; i += 1) {

        var mod = (!test && ( (bits >> i) & 1) == 1);

        if (i < 8) {
          _modules[8][_moduleCount - i - 1] = mod;
        } else if (i < 9) {
          _modules[8][15 - i - 1 + 1] = mod;
        } else {
          _modules[8][15 - i - 1] = mod;
        }
      }

      // fixed module
      _modules[_moduleCount - 8][8] = (!test);
    };

    var mapData = function(data, maskPattern) {

      var inc = -1;
      var row = _moduleCount - 1;
      var bitIndex = 7;
      var byteIndex = 0;
      var maskFunc = QRUtil.getMaskFunction(maskPattern);

      for (var col = _moduleCount - 1; col > 0; col -= 2) {

        if (col == 6) col -= 1;

        while (true) {

          for (var c = 0; c < 2; c += 1) {

            if (_modules[row][col - c] == null) {

              var dark = false;

              if (byteIndex < data.length) {
                dark = ( ( (data[byteIndex] >>> bitIndex) & 1) == 1);
              }

              var mask = maskFunc(row, col - c);

              if (mask) {
                dark = !dark;
              }

              _modules[row][col - c] = dark;
              bitIndex -= 1;

              if (bitIndex == -1) {
                byteIndex += 1;
                bitIndex = 7;
              }
            }
          }

          row += inc;

          if (row < 0 || _moduleCount <= row) {
            row -= inc;
            inc = -inc;
            break;
          }
        }
      }
    };

    var createBytes = function(buffer, rsBlocks) {

      var offset = 0;

      var maxDcCount = 0;
      var maxEcCount = 0;

      var dcdata = new Array(rsBlocks.length);
      var ecdata = new Array(rsBlocks.length);

      for (var r = 0; r < rsBlocks.length; r += 1) {

        var dcCount = rsBlocks[r].dataCount;
        var ecCount = rsBlocks[r].totalCount - dcCount;

        maxDcCount = Math.max(maxDcCount, dcCount);
        maxEcCount = Math.max(maxEcCount, ecCount);

        dcdata[r] = new Array(dcCount);

        for (var i = 0; i < dcdata[r].length; i += 1) {
          dcdata[r][i] = 0xff & buffer.getBuffer()[i + offset];
        }
        offset += dcCount;

        var rsPoly = QRUtil.getErrorCorrectPolynomial(ecCount);
        var rawPoly = qrPolynomial(dcdata[r], rsPoly.getLength() - 1);

        var modPoly = rawPoly.mod(rsPoly);
        ecdata[r] = new Array(rsPoly.getLength() - 1);
        for (var i = 0; i < ecdata[r].length; i += 1) {
          var modIndex = i + modPoly.getLength() - ecdata[r].length;
          ecdata[r][i] = (modIndex >= 0)? modPoly.getAt(modIndex) : 0;
        }
      }

      var totalCodeCount = 0;
      for (var i = 0; i < rsBlocks.length; i += 1) {
        totalCodeCount += rsBlocks[i].totalCount;
      }

      var data = new Array(totalCodeCount);
      var index = 0;

      for (var i = 0; i < maxDcCount; i += 1) {
        for (var r = 0; r < rsBlocks.length; r += 1) {
          if (i < dcdata[r].length) {
            data[index] = dcdata[r][i];
            index += 1;
          }
        }
      }

      for (var i = 0; i < maxEcCount; i += 1) {
        for (var r = 0; r < rsBlocks.length; r += 1) {
          if (i < ecdata[r].length) {
            data[index] = ecdata[r][i];
            index += 1;
          }
        }
      }

      return data;
    };

    var createData = function(typeNumber, errorCorrectionLevel, dataList) {

      var rsBlocks = QRRSBlock.getRSBlocks(typeNumber, errorCorrectionLevel);

      var buffer = qrBitBuffer();

      for (var i = 0; i < dataList.length; i += 1) {
        var data = dataList[i];
        buffer.put(data.getMode(), 4);
        buffer.put(data.getLength(), QRUtil.getLengthInBits(data.getMode(), typeNumber) );
        data.write(buffer);
      }

      // calc num max data.
      var totalDataCount = 0;
      for (var i = 0; i < rsBlocks.length; i += 1) {
        totalDataCount += rsBlocks[i].dataCount;
      }

      if (buffer.getLengthInBits() > totalDataCount * 8) {
        throw 'code length overflow. ('
          + buffer.getLengthInBits()
          + '>'
          + totalDataCount * 8
          + ')';
      }

      // end code
      if (buffer.getLengthInBits() + 4 <= totalDataCount * 8) {
        buffer.put(0, 4);
      }

      // padding
      while (buffer.getLengthInBits() % 8 != 0) {
        buffer.putBit(false);
      }

      // padding
      while (true) {

        if (buffer.getLengthInBits() >= totalDataCount * 8) {
          break;
        }
        buffer.put(PAD0, 8);

        if (buffer.getLengthInBits() >= totalDataCount * 8) {
          break;
        }
        buffer.put(PAD1, 8);
      }

      return createBytes(buffer, rsBlocks);
    };

    _this.addData = function(data, mode) {

      mode = mode || 'Byte';

      var newData = null;

      switch(mode) {
      case 'Numeric' :
        newData = qrNumber(data);
        break;
      case 'Alphanumeric' :
        newData = qrAlphaNum(data);
        break;
      case 'Byte' :
        newData = qr8BitByte(data);
        break;
      case 'Kanji' :
        newData = qrKanji(data);
        break;
      default :
        throw 'mode:' + mode;
      }

      _dataList.push(newData);
      _dataCache = null;
    };

    _this.isDark = function(row, col) {
      if (row < 0 || _moduleCount <= row || col < 0 || _moduleCount <= col) {
        throw row + ',' + col;
      }
      return _modules[row][col];
    };

    _this.getModuleCount = function() {
      return _moduleCount;
    };

    _this.make = function() {
      if (_typeNumber < 1) {
        var typeNumber = 1;

        for (; typeNumber < 40; typeNumber++) {
          var rsBlocks = QRRSBlock.getRSBlocks(typeNumber, _errorCorrectionLevel);
          var buffer = qrBitBuffer();

          for (var i = 0; i < _dataList.length; i++) {
            var data = _dataList[i];
            buffer.put(data.getMode(), 4);
            buffer.put(data.getLength(), QRUtil.getLengthInBits(data.getMode(), typeNumber) );
            data.write(buffer);
          }

          var totalDataCount = 0;
          for (var i = 0; i < rsBlocks.length; i++) {
            totalDataCount += rsBlocks[i].dataCount;
          }

          if (buffer.getLengthInBits() <= totalDataCount * 8) {
            break;
          }
        }

        _typeNumber = typeNumber;
      }

      makeImpl(false, getBestMaskPattern() );
    };

    _this.createTableTag = function(cellSize, margin) {

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      var qrHtml = '';

      qrHtml += '<table style="';
      qrHtml += ' border-width: 0px; border-style: none;';
      qrHtml += ' border-collapse: collapse;';
      qrHtml += ' padding: 0px; margin: ' + margin + 'px;';
      qrHtml += '">';
      qrHtml += '<tbody>';

      for (var r = 0; r < _this.getModuleCount(); r += 1) {

        qrHtml += '<tr>';

        for (var c = 0; c < _this.getModuleCount(); c += 1) {
          qrHtml += '<td style="';
          qrHtml += ' border-width: 0px; border-style: none;';
          qrHtml += ' border-collapse: collapse;';
          qrHtml += ' padding: 0px; margin: 0px;';
          qrHtml += ' width: ' + cellSize + 'px;';
          qrHtml += ' height: ' + cellSize + 'px;';
          qrHtml += ' background-color: ';
          qrHtml += _this.isDark(r, c)? '#000000' : '#ffffff';
          qrHtml += ';';
          qrHtml += '"/>';
        }

        qrHtml += '</tr>';
      }

      qrHtml += '</tbody>';
      qrHtml += '</table>';

      return qrHtml;
    };

    _this.createSvgTag = function(cellSize, margin, alt, title) {

      var opts = {};
      if (typeof arguments[0] == 'object') {
        // Called by options.
        opts = arguments[0];
        // overwrite cellSize and margin.
        cellSize = opts.cellSize;
        margin = opts.margin;
        alt = opts.alt;
        title = opts.title;
      }

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      // Compose alt property surrogate
      alt = (typeof alt === 'string') ? {text: alt} : alt || {};
      alt.text = alt.text || null;
      alt.id = (alt.text) ? alt.id || 'qrcode-description' : null;

      // Compose title property surrogate
      title = (typeof title === 'string') ? {text: title} : title || {};
      title.text = title.text || null;
      title.id = (title.text) ? title.id || 'qrcode-title' : null;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var c, mc, r, mr, qrSvg='', rect;

      rect = 'l' + cellSize + ',0 0,' + cellSize +
        ' -' + cellSize + ',0 0,-' + cellSize + 'z ';

      qrSvg += '<svg version="1.1" xmlns="http://www.w3.org/2000/svg"';
      qrSvg += !opts.scalable ? ' width="' + size + 'px" height="' + size + 'px"' : '';
      qrSvg += ' viewBox="0 0 ' + size + ' ' + size + '" ';
      qrSvg += ' preserveAspectRatio="xMinYMin meet"';
      qrSvg += (title.text || alt.text) ? ' role="img" aria-labelledby="' +
          escapeXml([title.id, alt.id].join(' ').trim() ) + '"' : '';
      qrSvg += '>';
      qrSvg += (title.text) ? '<title id="' + escapeXml(title.id) + '">' +
          escapeXml(title.text) + '</title>' : '';
      qrSvg += (alt.text) ? '<description id="' + escapeXml(alt.id) + '">' +
          escapeXml(alt.text) + '</description>' : '';
      qrSvg += '<rect width="100%" height="100%" fill="white" cx="0" cy="0"/>';
      qrSvg += '<path d="';

      for (r = 0; r < _this.getModuleCount(); r += 1) {
        mr = r * cellSize + margin;
        for (c = 0; c < _this.getModuleCount(); c += 1) {
          if (_this.isDark(r, c) ) {
            mc = c*cellSize+margin;
            qrSvg += 'M' + mc + ',' + mr + rect;
          }
        }
      }

      qrSvg += '" stroke="transparent" fill="black"/>';
      qrSvg += '</svg>';

      return qrSvg;
    };

    _this.createDataURL = function(cellSize, margin) {

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var min = margin;
      var max = size - margin;

      return createDataURL(size, size, function(x, y) {
        if (min <= x && x < max && min <= y && y < max) {
          var c = Math.floor( (x - min) / cellSize);
          var r = Math.floor( (y - min) / cellSize);
          return _this.isDark(r, c)? 0 : 1;
        } else {
          return 1;
        }
      } );
    };

    _this.createImgTag = function(cellSize, margin, alt) {

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;

      var img = '';
      img += '<img';
      img += '\u0020src="';
      img += _this.createDataURL(cellSize, margin);
      img += '"';
      img += '\u0020width="';
      img += size;
      img += '"';
      img += '\u0020height="';
      img += size;
      img += '"';
      if (alt) {
        img += '\u0020alt="';
        img += escapeXml(alt);
        img += '"';
      }
      img += '/>';

      return img;
    };

    var escapeXml = function(s) {
      var escaped = '';
      for (var i = 0; i < s.length; i += 1) {
        var c = s.charAt(i);
        switch(c) {
        case '<': escaped += '&lt;'; break;
        case '>': escaped += '&gt;'; break;
        case '&': escaped += '&amp;'; break;
        case '"': escaped += '&quot;'; break;
        default : escaped += c; break;
        }
      }
      return escaped;
    };

    var _createHalfASCII = function(margin) {
      var cellSize = 1;
      margin = (typeof margin == 'undefined')? cellSize * 2 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var min = margin;
      var max = size - margin;

      var y, x, r1, r2, p;

      var blocks = {
        '██': '█',
        '█ ': '▀',
        ' █': '▄',
        '  ': ' '
      };

      var blocksLastLineNoMargin = {
        '██': '▀',
        '█ ': '▀',
        ' █': ' ',
        '  ': ' '
      };

      var ascii = '';
      for (y = 0; y < size; y += 2) {
        r1 = Math.floor((y - min) / cellSize);
        r2 = Math.floor((y + 1 - min) / cellSize);
        for (x = 0; x < size; x += 1) {
          p = '█';

          if (min <= x && x < max && min <= y && y < max && _this.isDark(r1, Math.floor((x - min) / cellSize))) {
            p = ' ';
          }

          if (min <= x && x < max && min <= y+1 && y+1 < max && _this.isDark(r2, Math.floor((x - min) / cellSize))) {
            p += ' ';
          }
          else {
            p += '█';
          }

          // Output 2 characters per pixel, to create full square. 1 character per pixels gives only half width of square.
          ascii += (margin < 1 && y+1 >= max) ? blocksLastLineNoMargin[p] : blocks[p];
        }

        ascii += '\n';
      }

      if (size % 2 && margin > 0) {
        return ascii.substring(0, ascii.length - size - 1) + Array(size+1).join('▀');
      }

      return ascii.substring(0, ascii.length-1);
    };

    _this.createASCII = function(cellSize, margin) {
      cellSize = cellSize || 1;

      if (cellSize < 2) {
        return _createHalfASCII(margin);
      }

      cellSize -= 1;
      margin = (typeof margin == 'undefined')? cellSize * 2 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var min = margin;
      var max = size - margin;

      var y, x, r, p;

      var white = Array(cellSize+1).join('██');
      var black = Array(cellSize+1).join('  ');

      var ascii = '';
      var line = '';
      for (y = 0; y < size; y += 1) {
        r = Math.floor( (y - min) / cellSize);
        line = '';
        for (x = 0; x < size; x += 1) {
          p = 1;

          if (min <= x && x < max && min <= y && y < max && _this.isDark(r, Math.floor((x - min) / cellSize))) {
            p = 0;
          }

          // Output 2 characters per pixel, to create full square. 1 character per pixels gives only half width of square.
          line += p ? white : black;
        }

        for (r = 0; r < cellSize; r += 1) {
          ascii += line + '\n';
        }
      }

      return ascii.substring(0, ascii.length-1);
    };

    _this.renderTo2dContext = function(context, cellSize) {
      cellSize = cellSize || 2;
      var length = _this.getModuleCount();
      for (var row = 0; row < length; row++) {
        for (var col = 0; col < length; col++) {
          context.fillStyle = _this.isDark(row, col) ? 'black' : 'white';
          context.fillRect(row * cellSize, col * cellSize, cellSize, cellSize);
        }
      }
    }

    return _this;
  };

  //---------------------------------------------------------------------
  // qrcode.stringToBytes
  //---------------------------------------------------------------------

  qrcode.stringToBytesFuncs = {
    'default' : function(s) {
      var bytes = [];
      for (var i = 0; i < s.length; i += 1) {
        var c = s.charCodeAt(i);
        bytes.push(c & 0xff);
      }
      return bytes;
    }
  };

  qrcode.stringToBytes = qrcode.stringToBytesFuncs['default'];

  //---------------------------------------------------------------------
  // qrcode.createStringToBytes
  //---------------------------------------------------------------------

  /**
   * @param unicodeData base64 string of byte array.
   * [16bit Unicode],[16bit Bytes], ...
   * @param numChars
   */
  qrcode.createStringToBytes = function(unicodeData, numChars) {

    // create conversion map.

    var unicodeMap = function() {

      var bin = base64DecodeInputStream(unicodeData);
      var read = function() {
        var b = bin.read();
        if (b == -1) throw 'eof';
        return b;
      };

      var count = 0;
      var unicodeMap = {};
      while (true) {
        var b0 = bin.read();
        if (b0 == -1) break;
        var b1 = read();
        var b2 = read();
        var b3 = read();
        var k = String.fromCharCode( (b0 << 8) | b1);
        var v = (b2 << 8) | b3;
        unicodeMap[k] = v;
        count += 1;
      }
      if (count != numChars) {
        throw count + ' != ' + numChars;
      }

      return unicodeMap;
    }();

    var unknownChar = '?'.charCodeAt(0);

    return function(s) {
      var bytes = [];
      for (var i = 0; i < s.length; i += 1) {
        var c = s.charCodeAt(i);
        if (c < 128) {
          bytes.push(c);
        } else {
          var b = unicodeMap[s.charAt(i)];
          if (typeof b == 'number') {
            if ( (b & 0xff) == b) {
              // 1byte
              bytes.push(b);
            } else {
              // 2bytes
              bytes.push(b >>> 8);
              bytes.push(b & 0xff);
            }
          } else {
            bytes.push(unknownChar);
          }
        }
      }
      return bytes;
    };
  };

  //---------------------------------------------------------------------
  // QRMode
  //---------------------------------------------------------------------

  var QRMode = {
    MODE_NUMBER :    1 << 0,
    MODE_ALPHA_NUM : 1 << 1,
    MODE_8BIT_BYTE : 1 << 2,
    MODE_KANJI :     1 << 3
  };

  //---------------------------------------------------------------------
  // QRErrorCorrectionLevel
  //---------------------------------------------------------------------

  var QRErrorCorrectionLevel = {
    L : 1,
    M : 0,
    Q : 3,
    H : 2
  };

  //---------------------------------------------------------------------
  // QRMaskPattern
  //---------------------------------------------------------------------

  var QRMaskPattern = {
    PATTERN000 : 0,
    PATTERN001 : 1,
    PATTERN010 : 2,
    PATTERN011 : 3,
    PATTERN100 : 4,
    PATTERN101 : 5,
    PATTERN110 : 6,
    PATTERN111 : 7
  };

  //---------------------------------------------------------------------
  // QRUtil
  //---------------------------------------------------------------------

  var QRUtil = function() {

    var PATTERN_POSITION_TABLE = [
      [],
      [6, 18],
      [6, 22],
      [6, 26],
      [6, 30],
      [6, 34],
      [6, 22, 38],
      [6, 24, 42],
      [6, 26, 46],
      [6, 28, 50],
      [6, 30, 54],
      [6, 32, 58],
      [6, 34, 62],
      [6, 26, 46, 66],
      [6, 26, 48, 70],
      [6, 26, 50, 74],
      [6, 30, 54, 78],
      [6, 30, 56, 82],
      [6, 30, 58, 86],
      [6, 34, 62, 90],
      [6, 28, 50, 72, 94],
      [6, 26, 50, 74, 98],
      [6, 30, 54, 78, 102],
      [6, 28, 54, 80, 106],
      [6, 32, 58, 84, 110],
      [6, 30, 58, 86, 114],
      [6, 34, 62, 90, 118],
      [6, 26, 50, 74, 98, 122],
      [6, 30, 54, 78, 102, 126],
      [6, 26, 52, 78, 104, 130],
      [6, 30, 56, 82, 108, 134],
      [6, 34, 60, 86, 112, 138],
      [6, 30, 58, 86, 114, 142],
      [6, 34, 62, 90, 118, 146],
      [6, 30, 54, 78, 102, 126, 150],
      [6, 24, 50, 76, 102, 128, 154],
      [6, 28, 54, 80, 106, 132, 158],
      [6, 32, 58, 84, 110, 136, 162],
      [6, 26, 54, 82, 110, 138, 166],
      [6, 30, 58, 86, 114, 142, 170]
    ];
    var G15 = (1 << 10) | (1 << 8) | (1 << 5) | (1 << 4) | (1 << 2) | (1 << 1) | (1 << 0);
    var G18 = (1 << 12) | (1 << 11) | (1 << 10) | (1 << 9) | (1 << 8) | (1 << 5) | (1 << 2) | (1 << 0);
    var G15_MASK = (1 << 14) | (1 << 12) | (1 << 10) | (1 << 4) | (1 << 1);

    var _this = {};

    var getBCHDigit = function(data) {
      var digit = 0;
      while (data != 0) {
        digit += 1;
        data >>>= 1;
      }
      return digit;
    };

    _this.getBCHTypeInfo = function(data) {
      var d = data << 10;
      while (getBCHDigit(d) - getBCHDigit(G15) >= 0) {
        d ^= (G15 << (getBCHDigit(d) - getBCHDigit(G15) ) );
      }
      return ( (data << 10) | d) ^ G15_MASK;
    };

    _this.getBCHTypeNumber = function(data) {
      var d = data << 12;
      while (getBCHDigit(d) - getBCHDigit(G18) >= 0) {
        d ^= (G18 << (getBCHDigit(d) - getBCHDigit(G18) ) );
      }
      return (data << 12) | d;
    };

    _this.getPatternPosition = function(typeNumber) {
      return PATTERN_POSITION_TABLE[typeNumber - 1];
    };

    _this.getMaskFunction = function(maskPattern) {

      switch (maskPattern) {

      case QRMaskPattern.PATTERN000 :
        return function(i, j) { return (i + j) % 2 == 0; };
      case QRMaskPattern.PATTERN001 :
        return function(i, j) { return i % 2 == 0; };
      case QRMaskPattern.PATTERN010 :
        return function(i, j) { return j % 3 == 0; };
      case QRMaskPattern.PATTERN011 :
        return function(i, j) { return (i + j) % 3 == 0; };
      case QRMaskPattern.PATTERN100 :
        return function(i, j) { return (Math.floor(i / 2) + Math.floor(j / 3) ) % 2 == 0; };
      case QRMaskPattern.PATTERN101 :
        return function(i, j) { return (i * j) % 2 + (i * j) % 3 == 0; };
      case QRMaskPattern.PATTERN110 :
        return function(i, j) { return ( (i * j) % 2 + (i * j) % 3) % 2 == 0; };
      case QRMaskPattern.PATTERN111 :
        return function(i, j) { return ( (i * j) % 3 + (i + j) % 2) % 2 == 0; };

      default :
        throw 'bad maskPattern:' + maskPattern;
      }
    };

    _this.getErrorCorrectPolynomial = function(errorCorrectLength) {
      var a = qrPolynomial([1], 0);
      for (var i = 0; i < errorCorrectLength; i += 1) {
        a = a.multiply(qrPolynomial([1, QRMath.gexp(i)], 0) );
      }
      return a;
    };

    _this.getLengthInBits = function(mode, type) {

      if (1 <= type && type < 10) {

        // 1 - 9

        switch(mode) {
        case QRMode.MODE_NUMBER    : return 10;
        case QRMode.MODE_ALPHA_NUM : return 9;
        case QRMode.MODE_8BIT_BYTE : return 8;
        case QRMode.MODE_KANJI     : return 8;
        default :
          throw 'mode:' + mode;
        }

      } else if (type < 27) {

        // 10 - 26

        switch(mode) {
        case QRMode.MODE_NUMBER    : return 12;
        case QRMode.MODE_ALPHA_NUM : return 11;
        case QRMode.MODE_8BIT_BYTE : return 16;
        case QRMode.MODE_KANJI     : return 10;
        default :
          throw 'mode:' + mode;
        }

      } else if (type < 41) {

        // 27 - 40

        switch(mode) {
        case QRMode.MODE_NUMBER    : return 14;
        case QRMode.MODE_ALPHA_NUM : return 13;
        case QRMode.MODE_8BIT_BYTE : return 16;
        case QRMode.MODE_KANJI     : return 12;
        default :
          throw 'mode:' + mode;
        }

      } else {
        throw 'type:' + type;
      }
    };

    _this.getLostPoint = function(qrcode) {

      var moduleCount = qrcode.getModuleCount();

      var lostPoint = 0;

      // LEVEL1

      for (var row = 0; row < moduleCount; row += 1) {
        for (var col = 0; col < moduleCount; col += 1) {

          var sameCount = 0;
          var dark = qrcode.isDark(row, col);

          for (var r = -1; r <= 1; r += 1) {

            if (row + r < 0 || moduleCount <= row + r) {
              continue;
            }

            for (var c = -1; c <= 1; c += 1) {

              if (col + c < 0 || moduleCount <= col + c) {
                continue;
              }

              if (r == 0 && c == 0) {
                continue;
              }

              if (dark == qrcode.isDark(row + r, col + c) ) {
                sameCount += 1;
              }
            }
          }

          if (sameCount > 5) {
            lostPoint += (3 + sameCount - 5);
          }
        }
      };

      // LEVEL2

      for (var row = 0; row < moduleCount - 1; row += 1) {
        for (var col = 0; col < moduleCount - 1; col += 1) {
          var count = 0;
          if (qrcode.isDark(row, col) ) count += 1;
          if (qrcode.isDark(row + 1, col) ) count += 1;
          if (qrcode.isDark(row, col + 1) ) count += 1;
          if (qrcode.isDark(row + 1, col + 1) ) count += 1;
          if (count == 0 || count == 4) {
            lostPoint += 3;
          }
        }
      }

      // LEVEL3

      for (var row = 0; row < moduleCount; row += 1) {
        for (var col = 0; col < moduleCount - 6; col += 1) {
          if (qrcode.isDark(row, col)
              && !qrcode.isDark(row, col + 1)
              &&  qrcode.isDark(row, col + 2)
              &&  qrcode.isDark(row, col + 3)
              &&  qrcode.isDark(row, col + 4)
              && !qrcode.isDark(row, col + 5)
              &&  qrcode.isDark(row, col + 6) ) {
            lostPoint += 40;
          }
        }
      }

      for (var col = 0; col < moduleCount; col += 1) {
        for (var row = 0; row < moduleCount - 6; row += 1) {
          if (qrcode.isDark(row, col)
              && !qrcode.isDark(row + 1, col)
              &&  qrcode.isDark(row + 2, col)
              &&  qrcode.isDark(row + 3, col)
              &&  qrcode.isDark(row + 4, col)
              && !qrcode.isDark(row + 5, col)
              &&  qrcode.isDark(row + 6, col) ) {
            lostPoint += 40;
          }
        }
      }

      // LEVEL4

      var darkCount = 0;

      for (var col = 0; col < moduleCount; col += 1) {
        for (var row = 0; row < moduleCount; row += 1) {
          if (qrcode.isDark(row, col) ) {
            darkCount += 1;
          }
        }
      }

      var ratio = Math.abs(100 * darkCount / moduleCount / moduleCount - 50) / 5;
      lostPoint += ratio * 10;

      return lostPoint;
    };

    return _this;
  }();

  //---------------------------------------------------------------------
  // QRMath
  //---------------------------------------------------------------------

  var QRMath = function() {

    var EXP_TABLE = new Array(256);
    var LOG_TABLE = new Array(256);

    // initialize tables
    for (var i = 0; i < 8; i += 1) {
      EXP_TABLE[i] = 1 << i;
    }
    for (var i = 8; i < 256; i += 1) {
      EXP_TABLE[i] = EXP_TABLE[i - 4]
        ^ EXP_TABLE[i - 5]
        ^ EXP_TABLE[i - 6]
        ^ EXP_TABLE[i - 8];
    }
    for (var i = 0; i < 255; i += 1) {
      LOG_TABLE[EXP_TABLE[i] ] = i;
    }

    var _this = {};

    _this.glog = function(n) {

      if (n < 1) {
        throw 'glog(' + n + ')';
      }

      return LOG_TABLE[n];
    };

    _this.gexp = function(n) {

      while (n < 0) {
        n += 255;
      }

      while (n >= 256) {
        n -= 255;
      }

      return EXP_TABLE[n];
    };

    return _this;
  }();

  //---------------------------------------------------------------------
  // qrPolynomial
  //---------------------------------------------------------------------

  function qrPolynomial(num, shift) {

    if (typeof num.length == 'undefined') {
      throw num.length + '/' + shift;
    }

    var _num = function() {
      var offset = 0;
      while (offset < num.length && num[offset] == 0) {
        offset += 1;
      }
      var _num = new Array(num.length - offset + shift);
      for (var i = 0; i < num.length - offset; i += 1) {
        _num[i] = num[i + offset];
      }
      return _num;
    }();

    var _this = {};

    _this.getAt = function(index) {
      return _num[index];
    };

    _this.getLength = function() {
      return _num.length;
    };

    _this.multiply = function(e) {

      var num = new Array(_this.getLength() + e.getLength() - 1);

      for (var i = 0; i < _this.getLength(); i += 1) {
        for (var j = 0; j < e.getLength(); j += 1) {
          num[i + j] ^= QRMath.gexp(QRMath.glog(_this.getAt(i) ) + QRMath.glog(e.getAt(j) ) );
        }
      }

      return qrPolynomial(num, 0);
    };

    _this.mod = function(e) {

      if (_this.getLength() - e.getLength() < 0) {
        return _this;
      }

      var ratio = QRMath.glog(_this.getAt(0) ) - QRMath.glog(e.getAt(0) );

      var num = new Array(_this.getLength() );
      for (var i = 0; i < _this.getLength(); i += 1) {
        num[i] = _this.getAt(i);
      }

      for (var i = 0; i < e.getLength(); i += 1) {
        num[i] ^= QRMath.gexp(QRMath.glog(e.getAt(i) ) + ratio);
      }

      // recursive call
      return qrPolynomial(num, 0).mod(e);
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // QRRSBlock
  //---------------------------------------------------------------------

  var QRRSBlock = function() {

    var RS_BLOCK_TABLE = [

      // L
      // M
      // Q
      // H

      // 1
      [1, 26, 19],
      [1, 26, 16],
      [1, 26, 13],
      [1, 26, 9],

      // 2
      [1, 44, 34],
      [1, 44, 28],
      [1, 44, 22],
      [1, 44, 16],

      // 3
      [1, 70, 55],
      [1, 70, 44],
      [2, 35, 17],
      [2, 35, 13],

      // 4
      [1, 100, 80],
      [2, 50, 32],
      [2, 50, 24],
      [4, 25, 9],

      // 5
      [1, 134, 108],
      [2, 67, 43],
      [2, 33, 15, 2, 34, 16],
      [2, 33, 11, 2, 34, 12],

      // 6
      [2, 86, 68],
      [4, 43, 27],
      [4, 43, 19],
      [4, 43, 15],

      // 7
      [2, 98, 78],
      [4, 49, 31],
      [2, 32, 14, 4, 33, 15],
      [4, 39, 13, 1, 40, 14],

      // 8
      [2, 121, 97],
      [2, 60, 38, 2, 61, 39],
      [4, 40, 18, 2, 41, 19],
      [4, 40, 14, 2, 41, 15],

      // 9
      [2, 146, 116],
      [3, 58, 36, 2, 59, 37],
      [4, 36, 16, 4, 37, 17],
      [4, 36, 12, 4, 37, 13],

      // 10
      [2, 86, 68, 2, 87, 69],
      [4, 69, 43, 1, 70, 44],
      [6, 43, 19, 2, 44, 20],
      [6, 43, 15, 2, 44, 16],

      // 11
      [4, 101, 81],
      [1, 80, 50, 4, 81, 51],
      [4, 50, 22, 4, 51, 23],
      [3, 36, 12, 8, 37, 13],

      // 12
      [2, 116, 92, 2, 117, 93],
      [6, 58, 36, 2, 59, 37],
      [4, 46, 20, 6, 47, 21],
      [7, 42, 14, 4, 43, 15],

      // 13
      [4, 133, 107],
      [8, 59, 37, 1, 60, 38],
      [8, 44, 20, 4, 45, 21],
      [12, 33, 11, 4, 34, 12],

      // 14
      [3, 145, 115, 1, 146, 116],
      [4, 64, 40, 5, 65, 41],
      [11, 36, 16, 5, 37, 17],
      [11, 36, 12, 5, 37, 13],

      // 15
      [5, 109, 87, 1, 110, 88],
      [5, 65, 41, 5, 66, 42],
      [5, 54, 24, 7, 55, 25],
      [11, 36, 12, 7, 37, 13],

      // 16
      [5, 122, 98, 1, 123, 99],
      [7, 73, 45, 3, 74, 46],
      [15, 43, 19, 2, 44, 20],
      [3, 45, 15, 13, 46, 16],

      // 17
      [1, 135, 107, 5, 136, 108],
      [10, 74, 46, 1, 75, 47],
      [1, 50, 22, 15, 51, 23],
      [2, 42, 14, 17, 43, 15],

      // 18
      [5, 150, 120, 1, 151, 121],
      [9, 69, 43, 4, 70, 44],
      [17, 50, 22, 1, 51, 23],
      [2, 42, 14, 19, 43, 15],

      // 19
      [3, 141, 113, 4, 142, 114],
      [3, 70, 44, 11, 71, 45],
      [17, 47, 21, 4, 48, 22],
      [9, 39, 13, 16, 40, 14],

      // 20
      [3, 135, 107, 5, 136, 108],
      [3, 67, 41, 13, 68, 42],
      [15, 54, 24, 5, 55, 25],
      [15, 43, 15, 10, 44, 16],

      // 21
      [4, 144, 116, 4, 145, 117],
      [17, 68, 42],
      [17, 50, 22, 6, 51, 23],
      [19, 46, 16, 6, 47, 17],

      // 22
      [2, 139, 111, 7, 140, 112],
      [17, 74, 46],
      [7, 54, 24, 16, 55, 25],
      [34, 37, 13],

      // 23
      [4, 151, 121, 5, 152, 122],
      [4, 75, 47, 14, 76, 48],
      [11, 54, 24, 14, 55, 25],
      [16, 45, 15, 14, 46, 16],

      // 24
      [6, 147, 117, 4, 148, 118],
      [6, 73, 45, 14, 74, 46],
      [11, 54, 24, 16, 55, 25],
      [30, 46, 16, 2, 47, 17],

      // 25
      [8, 132, 106, 4, 133, 107],
      [8, 75, 47, 13, 76, 48],
      [7, 54, 24, 22, 55, 25],
      [22, 45, 15, 13, 46, 16],

      // 26
      [10, 142, 114, 2, 143, 115],
      [19, 74, 46, 4, 75, 47],
      [28, 50, 22, 6, 51, 23],
      [33, 46, 16, 4, 47, 17],

      // 27
      [8, 152, 122, 4, 153, 123],
      [22, 73, 45, 3, 74, 46],
      [8, 53, 23, 26, 54, 24],
      [12, 45, 15, 28, 46, 16],

      // 28
      [3, 147, 117, 10, 148, 118],
      [3, 73, 45, 23, 74, 46],
      [4, 54, 24, 31, 55, 25],
      [11, 45, 15, 31, 46, 16],

      // 29
      [7, 146, 116, 7, 147, 117],
      [21, 73, 45, 7, 74, 46],
      [1, 53, 23, 37, 54, 24],
      [19, 45, 15, 26, 46, 16],

      // 30
      [5, 145, 115, 10, 146, 116],
      [19, 75, 47, 10, 76, 48],
      [15, 54, 24, 25, 55, 25],
      [23, 45, 15, 25, 46, 16],

      // 31
      [13, 145, 115, 3, 146, 116],
      [2, 74, 46, 29, 75, 47],
      [42, 54, 24, 1, 55, 25],
      [23, 45, 15, 28, 46, 16],

      // 32
      [17, 145, 115],
      [10, 74, 46, 23, 75, 47],
      [10, 54, 24, 35, 55, 25],
      [19, 45, 15, 35, 46, 16],

      // 33
      [17, 145, 115, 1, 146, 116],
      [14, 74, 46, 21, 75, 47],
      [29, 54, 24, 19, 55, 25],
      [11, 45, 15, 46, 46, 16],

      // 34
      [13, 145, 115, 6, 146, 116],
      [14, 74, 46, 23, 75, 47],
      [44, 54, 24, 7, 55, 25],
      [59, 46, 16, 1, 47, 17],

      // 35
      [12, 151, 121, 7, 152, 122],
      [12, 75, 47, 26, 76, 48],
      [39, 54, 24, 14, 55, 25],
      [22, 45, 15, 41, 46, 16],

      // 36
      [6, 151, 121, 14, 152, 122],
      [6, 75, 47, 34, 76, 48],
      [46, 54, 24, 10, 55, 25],
      [2, 45, 15, 64, 46, 16],

      // 37
      [17, 152, 122, 4, 153, 123],
      [29, 74, 46, 14, 75, 47],
      [49, 54, 24, 10, 55, 25],
      [24, 45, 15, 46, 46, 16],

      // 38
      [4, 152, 122, 18, 153, 123],
      [13, 74, 46, 32, 75, 47],
      [48, 54, 24, 14, 55, 25],
      [42, 45, 15, 32, 46, 16],

      // 39
      [20, 147, 117, 4, 148, 118],
      [40, 75, 47, 7, 76, 48],
      [43, 54, 24, 22, 55, 25],
      [10, 45, 15, 67, 46, 16],

      // 40
      [19, 148, 118, 6, 149, 119],
      [18, 75, 47, 31, 76, 48],
      [34, 54, 24, 34, 55, 25],
      [20, 45, 15, 61, 46, 16]
    ];

    var qrRSBlock = function(totalCount, dataCount) {
      var _this = {};
      _this.totalCount = totalCount;
      _this.dataCount = dataCount;
      return _this;
    };

    var _this = {};

    var getRsBlockTable = function(typeNumber, errorCorrectionLevel) {

      switch(errorCorrectionLevel) {
      case QRErrorCorrectionLevel.L :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 0];
      case QRErrorCorrectionLevel.M :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 1];
      case QRErrorCorrectionLevel.Q :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 2];
      case QRErrorCorrectionLevel.H :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 3];
      default :
        return undefined;
      }
    };

    _this.getRSBlocks = function(typeNumber, errorCorrectionLevel) {

      var rsBlock = getRsBlockTable(typeNumber, errorCorrectionLevel);

      if (typeof rsBlock == 'undefined') {
        throw 'bad rs block @ typeNumber:' + typeNumber +
            '/errorCorrectionLevel:' + errorCorrectionLevel;
      }

      var length = rsBlock.length / 3;

      var list = [];

      for (var i = 0; i < length; i += 1) {

        var count = rsBlock[i * 3 + 0];
        var totalCount = rsBlock[i * 3 + 1];
        var dataCount = rsBlock[i * 3 + 2];

        for (var j = 0; j < count; j += 1) {
          list.push(qrRSBlock(totalCount, dataCount) );
        }
      }

      return list;
    };

    return _this;
  }();

  //---------------------------------------------------------------------
  // qrBitBuffer
  //---------------------------------------------------------------------

  var qrBitBuffer = function() {

    var _buffer = [];
    var _length = 0;

    var _this = {};

    _this.getBuffer = function() {
      return _buffer;
    };

    _this.getAt = function(index) {
      var bufIndex = Math.floor(index / 8);
      return ( (_buffer[bufIndex] >>> (7 - index % 8) ) & 1) == 1;
    };

    _this.put = function(num, length) {
      for (var i = 0; i < length; i += 1) {
        _this.putBit( ( (num >>> (length - i - 1) ) & 1) == 1);
      }
    };

    _this.getLengthInBits = function() {
      return _length;
    };

    _this.putBit = function(bit) {

      var bufIndex = Math.floor(_length / 8);
      if (_buffer.length <= bufIndex) {
        _buffer.push(0);
      }

      if (bit) {
        _buffer[bufIndex] |= (0x80 >>> (_length % 8) );
      }

      _length += 1;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qrNumber
  //---------------------------------------------------------------------

  var qrNumber = function(data) {

    var _mode = QRMode.MODE_NUMBER;
    var _data = data;

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return _data.length;
    };

    _this.write = function(buffer) {

      var data = _data;

      var i = 0;

      while (i + 2 < data.length) {
        buffer.put(strToNum(data.substring(i, i + 3) ), 10);
        i += 3;
      }

      if (i < data.length) {
        if (data.length - i == 1) {
          buffer.put(strToNum(data.substring(i, i + 1) ), 4);
        } else if (data.length - i == 2) {
          buffer.put(strToNum(data.substring(i, i + 2) ), 7);
        }
      }
    };

    var strToNum = function(s) {
      var num = 0;
      for (var i = 0; i < s.length; i += 1) {
        num = num * 10 + chatToNum(s.charAt(i) );
      }
      return num;
    };

    var chatToNum = function(c) {
      if ('0' <= c && c <= '9') {
        return c.charCodeAt(0) - '0'.charCodeAt(0);
      }
      throw 'illegal char :' + c;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qrAlphaNum
  //---------------------------------------------------------------------

  var qrAlphaNum = function(data) {

    var _mode = QRMode.MODE_ALPHA_NUM;
    var _data = data;

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return _data.length;
    };

    _this.write = function(buffer) {

      var s = _data;

      var i = 0;

      while (i + 1 < s.length) {
        buffer.put(
          getCode(s.charAt(i) ) * 45 +
          getCode(s.charAt(i + 1) ), 11);
        i += 2;
      }

      if (i < s.length) {
        buffer.put(getCode(s.charAt(i) ), 6);
      }
    };

    var getCode = function(c) {

      if ('0' <= c && c <= '9') {
        return c.charCodeAt(0) - '0'.charCodeAt(0);
      } else if ('A' <= c && c <= 'Z') {
        return c.charCodeAt(0) - 'A'.charCodeAt(0) + 10;
      } else {
        switch (c) {
        case ' ' : return 36;
        case '$' : return 37;
        case '%' : return 38;
        case '*' : return 39;
        case '+' : return 40;
        case '-' : return 41;
        case '.' : return 42;
        case '/' : return 43;
        case ':' : return 44;
        default :
          throw 'illegal char :' + c;
        }
      }
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qr8BitByte
  //---------------------------------------------------------------------

  var qr8BitByte = function(data) {

    var _mode = QRMode.MODE_8BIT_BYTE;
    var _data = data;
    var _bytes = qrcode.stringToBytes(data);

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return _bytes.length;
    };

    _this.write = function(buffer) {
      for (var i = 0; i < _bytes.length; i += 1) {
        buffer.put(_bytes[i], 8);
      }
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qrKanji
  //---------------------------------------------------------------------

  var qrKanji = function(data) {

    var _mode = QRMode.MODE_KANJI;
    var _data = data;

    var stringToBytes = qrcode.stringToBytesFuncs['SJIS'];
    if (!stringToBytes) {
      throw 'sjis not supported.';
    }
    !function(c, code) {
      // self test for sjis support.
      var test = stringToBytes(c);
      if (test.length != 2 || ( (test[0] << 8) | test[1]) != code) {
        throw 'sjis not supported.';
      }
    }('\u53cb', 0x9746);

    var _bytes = stringToBytes(data);

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return ~~(_bytes.length / 2);
    };

    _this.write = function(buffer) {

      var data = _bytes;

      var i = 0;

      while (i + 1 < data.length) {

        var c = ( (0xff & data[i]) << 8) | (0xff & data[i + 1]);

        if (0x8140 <= c && c <= 0x9FFC) {
          c -= 0x8140;
        } else if (0xE040 <= c && c <= 0xEBBF) {
          c -= 0xC140;
        } else {
          throw 'illegal char at ' + (i + 1) + '/' + c;
        }

        c = ( (c >>> 8) & 0xff) * 0xC0 + (c & 0xff);

        buffer.put(c, 13);

        i += 2;
      }

      if (i < data.length) {
        throw 'illegal char at ' + (i + 1);
      }
    };

    return _this;
  };

  //=====================================================================
  // GIF Support etc.
  //

  //---------------------------------------------------------------------
  // byteArrayOutputStream
  //---------------------------------------------------------------------

  var byteArrayOutputStream = function() {

    var _bytes = [];

    var _this = {};

    _this.writeByte = function(b) {
      _bytes.push(b & 0xff);
    };

    _this.writeShort = function(i) {
      _this.writeByte(i);
      _this.writeByte(i >>> 8);
    };

    _this.writeBytes = function(b, off, len) {
      off = off || 0;
      len = len || b.length;
      for (var i = 0; i < len; i += 1) {
        _this.writeByte(b[i + off]);
      }
    };

    _this.writeString = function(s) {
      for (var i = 0; i < s.length; i += 1) {
        _this.writeByte(s.charCodeAt(i) );
      }
    };

    _this.toByteArray = function() {
      return _bytes;
    };

    _this.toString = function() {
      var s = '';
      s += '[';
      for (var i = 0; i < _bytes.length; i += 1) {
        if (i > 0) {
          s += ',';
        }
        s += _bytes[i];
      }
      s += ']';
      return s;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // base64EncodeOutputStream
  //---------------------------------------------------------------------

  var base64EncodeOutputStream = function() {

    var _buffer = 0;
    var _buflen = 0;
    var _length = 0;
    var _base64 = '';

    var _this = {};

    var writeEncoded = function(b) {
      _base64 += String.fromCharCode(encode(b & 0x3f) );
    };

    var encode = function(n) {
      if (n < 0) {
        // error.
      } else if (n < 26) {
        return 0x41 + n;
      } else if (n < 52) {
        return 0x61 + (n - 26);
      } else if (n < 62) {
        return 0x30 + (n - 52);
      } else if (n == 62) {
        return 0x2b;
      } else if (n == 63) {
        return 0x2f;
      }
      throw 'n:' + n;
    };

    _this.writeByte = function(n) {

      _buffer = (_buffer << 8) | (n & 0xff);
      _buflen += 8;
      _length += 1;

      while (_buflen >= 6) {
        writeEncoded(_buffer >>> (_buflen - 6) );
        _buflen -= 6;
      }
    };

    _this.flush = function() {

      if (_buflen > 0) {
        writeEncoded(_buffer << (6 - _buflen) );
        _buffer = 0;
        _buflen = 0;
      }

      if (_length % 3 != 0) {
        // padding
        var padlen = 3 - _length % 3;
        for (var i = 0; i < padlen; i += 1) {
          _base64 += '=';
        }
      }
    };

    _this.toString = function() {
      return _base64;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // base64DecodeInputStream
  //---------------------------------------------------------------------

  var base64DecodeInputStream = function(str) {

    var _str = str;
    var _pos = 0;
    var _buffer = 0;
    var _buflen = 0;

    var _this = {};

    _this.read = function() {

      while (_buflen < 8) {

        if (_pos >= _str.length) {
          if (_buflen == 0) {
            return -1;
          }
          throw 'unexpected end of file./' + _buflen;
        }

        var c = _str.charAt(_pos);
        _pos += 1;

        if (c == '=') {
          _buflen = 0;
          return -1;
        } else if (c.match(/^\s$/) ) {
          // ignore if whitespace.
          continue;
        }

        _buffer = (_buffer << 6) | decode(c.charCodeAt(0) );
        _buflen += 6;
      }

      var n = (_buffer >>> (_buflen - 8) ) & 0xff;
      _buflen -= 8;
      return n;
    };

    var decode = function(c) {
      if (0x41 <= c && c <= 0x5a) {
        return c - 0x41;
      } else if (0x61 <= c && c <= 0x7a) {
        return c - 0x61 + 26;
      } else if (0x30 <= c && c <= 0x39) {
        return c - 0x30 + 52;
      } else if (c == 0x2b) {
        return 62;
      } else if (c == 0x2f) {
        return 63;
      } else {
        throw 'c:' + c;
      }
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // gifImage (B/W)
  //---------------------------------------------------------------------

  var gifImage = function(width, height) {

    var _width = width;
    var _height = height;
    var _data = new Array(width * height);

    var _this = {};

    _this.setPixel = function(x, y, pixel) {
      _data[y * _width + x] = pixel;
    };

    _this.write = function(out) {

      //---------------------------------
      // GIF Signature

      out.writeString('GIF87a');

      //---------------------------------
      // Screen Descriptor

      out.writeShort(_width);
      out.writeShort(_height);

      out.writeByte(0x80); // 2bit
      out.writeByte(0);
      out.writeByte(0);

      //---------------------------------
      // Global Color Map

      // black
      out.writeByte(0x00);
      out.writeByte(0x00);
      out.writeByte(0x00);

      // white
      out.writeByte(0xff);
      out.writeByte(0xff);
      out.writeByte(0xff);

      //---------------------------------
      // Image Descriptor

      out.writeString(',');
      out.writeShort(0);
      out.writeShort(0);
      out.writeShort(_width);
      out.writeShort(_height);
      out.writeByte(0);

      //---------------------------------
      // Local Color Map

      //---------------------------------
      // Raster Data

      var lzwMinCodeSize = 2;
      var raster = getLZWRaster(lzwMinCodeSize);

      out.writeByte(lzwMinCodeSize);

      var offset = 0;

      while (raster.length - offset > 255) {
        out.writeByte(255);
        out.writeBytes(raster, offset, 255);
        offset += 255;
      }

      out.writeByte(raster.length - offset);
      out.writeBytes(raster, offset, raster.length - offset);
      out.writeByte(0x00);

      //---------------------------------
      // GIF Terminator
      out.writeString(';');
    };

    var bitOutputStream = function(out) {

      var _out = out;
      var _bitLength = 0;
      var _bitBuffer = 0;

      var _this = {};

      _this.write = function(data, length) {

        if ( (data >>> length) != 0) {
          throw 'length over';
        }

        while (_bitLength + length >= 8) {
          _out.writeByte(0xff & ( (data << _bitLength) | _bitBuffer) );
          length -= (8 - _bitLength);
          data >>>= (8 - _bitLength);
          _bitBuffer = 0;
          _bitLength = 0;
        }

        _bitBuffer = (data << _bitLength) | _bitBuffer;
        _bitLength = _bitLength + length;
      };

      _this.flush = function() {
        if (_bitLength > 0) {
          _out.writeByte(_bitBuffer);
        }
      };

      return _this;
    };

    var getLZWRaster = function(lzwMinCodeSize) {

      var clearCode = 1 << lzwMinCodeSize;
      var endCode = (1 << lzwMinCodeSize) + 1;
      var bitLength = lzwMinCodeSize + 1;

      // Setup LZWTable
      var table = lzwTable();

      for (var i = 0; i < clearCode; i += 1) {
        table.add(String.fromCharCode(i) );
      }
      table.add(String.fromCharCode(clearCode) );
      table.add(String.fromCharCode(endCode) );

      var byteOut = byteArrayOutputStream();
      var bitOut = bitOutputStream(byteOut);

      // clear code
      bitOut.write(clearCode, bitLength);

      var dataIndex = 0;

      var s = String.fromCharCode(_data[dataIndex]);
      dataIndex += 1;

      while (dataIndex < _data.length) {

        var c = String.fromCharCode(_data[dataIndex]);
        dataIndex += 1;

        if (table.contains(s + c) ) {

          s = s + c;

        } else {

          bitOut.write(table.indexOf(s), bitLength);

          if (table.size() < 0xfff) {

            if (table.size() == (1 << bitLength) ) {
              bitLength += 1;
            }

            table.add(s + c);
          }

          s = c;
        }
      }

      bitOut.write(table.indexOf(s), bitLength);

      // end code
      bitOut.write(endCode, bitLength);

      bitOut.flush();

      return byteOut.toByteArray();
    };

    var lzwTable = function() {

      var _map = {};
      var _size = 0;

      var _this = {};

      _this.add = function(key) {
        if (_this.contains(key) ) {
          throw 'dup key:' + key;
        }
        _map[key] = _size;
        _size += 1;
      };

      _this.size = function() {
        return _size;
      };

      _this.indexOf = function(key) {
        return _map[key];
      };

      _this.contains = function(key) {
        return typeof _map[key] != 'undefined';
      };

      return _this;
    };

    return _this;
  };

  var createDataURL = function(width, height, getPixel) {
    var gif = gifImage(width, height);
    for (var y = 0; y < height; y += 1) {
      for (var x = 0; x < width; x += 1) {
        gif.setPixel(x, y, getPixel(x, y) );
      }
    }

    var b = byteArrayOutputStream();
    gif.write(b);

    var base64 = base64EncodeOutputStream();
    var bytes = b.toByteArray();
    for (var i = 0; i < bytes.length; i += 1) {
      base64.writeByte(bytes[i]);
    }
    base64.flush();

    return 'data:image/gif;base64,' + base64;
  };

  //---------------------------------------------------------------------
  // returns qrcode function.

  return qrcode;
}();

// multibyte support
!function() {

  qrcode.stringToBytesFuncs['UTF-8'] = function(s) {
    // http://stackoverflow.com/questions/18729405/how-to-convert-utf8-string-to-byte-array
    function toUTF8Array(str) {
      var utf8 = [];
      for (var i=0; i < str.length; i++) {
        var charcode = str.charCodeAt(i);
        if (charcode < 0x80) utf8.push(charcode);
        else if (charcode < 0x800) {
          utf8.push(0xc0 | (charcode >> 6),
              0x80 | (charcode & 0x3f));
        }
        else if (charcode < 0xd800 || charcode >= 0xe000) {
          utf8.push(0xe0 | (charcode >> 12),
              0x80 | ((charcode>>6) & 0x3f),
              0x80 | (charcode & 0x3f));
        }
        // surrogate pair
        else {
          i++;
          // UTF-16 encodes 0x10000-0x10FFFF by
          // subtracting 0x10000 and splitting the
          // 20 bits of 0x0-0xFFFFF into two halves
          charcode = 0x10000 + (((charcode & 0x3ff)<<10)
            | (str.charCodeAt(i) & 0x3ff));
          utf8.push(0xf0 | (charcode >>18),
              0x80 | ((charcode>>12) & 0x3f),
              0x80 | ((charcode>>6) & 0x3f),
              0x80 | (charcode & 0x3f));
        }
      }
      return utf8;
    }
    return toUTF8Array(s);
  };

}();

(function (factory) {
  if (typeof define === 'function' && define.amd) {
      define([], factory);
  } else if (typeof exports === 'object') {
      module.exports = factory();
  }
}(function () {
    return qrcode;
}));

;
/* Shared, deterministic curriculum format. No learner data in assignment links. */
(function(root){
  "use strict";
  function text(v,max,required){
    if(typeof v!=="string" || v.length>max || /[<>\x00-\x1f]/.test(v) || (required&&!v.trim())) throw Error("Invalid curriculum details.");
    return v.trim().replace(/\s+/g," ");
  }
  // v1: modules of one track. v2 adds "extra": [[catalog version, [module ids]], ...] for modules from other tracks.
  // A module's key is its two-digit id in the curriculum's own track, and "<track>/<id>" when it comes from another track.
  // An assignment without extra modules is always written as v1, so existing links keep their identifiers.
  var MAX_MIXED=50;
  function key(a,track,id){return track===a.track?id:track+"/"+id;}
  function pick(ids,t){
    if(!Array.isArray(ids) || ids.length>100 || new Set(ids).size!==ids.length) throw Error("Select at least 5 valid modules.");
    ids=ids.slice().sort();
    ids.forEach(function(id){var m=t.modules.find(function(m){return m.id===id;});if(!m) throw Error("This curriculum contains an unknown module.");if(!Number.isInteger(m.minutes)||m.minutes<1||m.minutes>480) throw Error("Invalid automatic reading-time estimate.");});
    return ids;
  }
  function normalize(a,catalog){
    var gone="This curriculum version is unavailable. Ask the assigning clinician for a new link.";
    if(!a || (a.v!==1&&a.v!==2) || typeof a.catalog!=="string" || !catalog.versions[a.catalog]) throw Error(gone);
    var t=catalog.versions[a.catalog];
    if(a.track!==t.id) throw Error("Select at least 5 valid modules.");
    var ids=pick(a.modules,t),extra=[],seen=new Set([t.id]),total=ids.length;
    if(a.v===2){
      if(!Array.isArray(a.extra) || a.extra.length>60) throw Error("Select at least 5 valid modules.");
      a.extra.forEach(function(x){
        if(!Array.isArray(x) || x.length!==2 || typeof x[0]!=="string" || !catalog.versions[x[0]]) throw Error(gone);
        var o=catalog.versions[x[0]];
        if(seen.has(o.id)) throw Error("This curriculum lists a track twice.");
        seen.add(o.id);
        var more=pick(x[1],o);if(!more.length) return;
        extra.push([x[0],more]);total+=more.length;
      });
      extra.sort(function(x,y){return catalog.versions[x[0]].id<catalog.versions[y[0]].id?-1:1;});
    }
    if(total<5 || total>100) throw Error("Select at least 5 valid modules.");
    if(extra.length && total>MAX_MIXED) throw Error("Choose up to "+MAX_MIXED+" modules when you combine tracks.");
    if(!Number.isInteger(a.perModule)||a.perModule<1||a.perModule>5) throw Error("Invalid assessment or reading-time requirements.");
    var due=a.completeBy||"";
    if(typeof due!=="string" || (due && (!/^\d{4}-\d{2}-\d{2}$/.test(due) || !Number.isFinite(Date.parse(due+"T00:00:00Z")) || new Date(due+"T00:00:00Z").toISOString().slice(0,10)!==due))) throw Error("Choose a valid completion date.");
    var out={v:extra.length?2:1,catalog:a.catalog,track:t.id,modules:ids};
    if(extra.length) out.extra=extra;
    var minutes={};selected(out,catalog).forEach(function(m){minutes[m.id]=m.minutes;});
    out.perModule=a.perModule;out.readMinutes=minutes;out.completeBy=due;out.title=text(a.title,120,true);
    out.assignedBy=text(a.assignedBy == null ? "" : a.assignedBy,80,false);out.facility=text(a.facility,100,false);
    return out;
  }
  function canonical(a){return JSON.stringify({v:a.v,catalog:a.catalog,track:a.track,modules:a.modules,extra:a.v===2?a.extra:undefined,perModule:a.perModule,completeBy:a.completeBy||"",title:a.title,assignedBy:a.assignedBy,facility:a.facility});}
  function encode(a){var bytes=new TextEncoder().encode(canonical(a)),bin="";bytes.forEach(function(b){bin+=String.fromCharCode(b);});return btoa(bin).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");}
  function decode(value){if(!value || value.length>5000 || !/^[A-Za-z0-9_-]+$/.test(value)) throw Error("Invalid curriculum link.");var bin=atob(value.replace(/-/g,"+").replace(/_/g,"/"));return JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(Uint8Array.from(bin,function(c){return c.charCodeAt(0);})));}
  async function id(a){var hash=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(canonical(a)));return Array.from(new Uint8Array(hash),function(b){return b.toString(16).padStart(2,"0");}).join("");}
  function parts(a){return [[a.catalog,a.modules]].concat(a.extra||[]);}
  // The chosen modules in order. id = the key above; mid = the module's own two-digit id in its track.
  function selected(a,c){
    var out=[];
    parts(a).forEach(function(x){var t=c.versions[x[0]];x[1].forEach(function(id){out.push(Object.assign({},t.modules.find(function(m){return m.id===id;}),{id:key(a,t.id,id),mid:id,track:t.id,trackName:t.name}));});});
    return out;
  }
  // Final-test questions for the chosen modules, from each track's frozen question bank. banks: {catalog version: bank}
  function questions(a,c,banks){
    var out=[];
    parts(a).forEach(function(x){var t=c.versions[x[0]];x[1].forEach(function(id){var m=banks[x[0]].modules.find(function(m){return m.id===id;});if(!m||!m.questions.length)throw Error("A selected module has no final-test questions.");out.push({id:key(a,t.id,id),questions:m.questions});});});
    return out;
  }
  // A module's saved entry in a per-track store such as rcm-cert-progress or rcm-cert-time.
  function record(store,m){return ((store||{})[m.track]||{})[m.mid];}
  function passing(r,m){return !!(r && r.p===true && Number.isInteger(r.s) && Number.isInteger(r.t) && r.t>0 && r.t<=500 && r.s<=r.t && r.s>=Math.max(m.pass||0,Math.ceil(r.t*.8)));}
  root.RCMCurriculum={normalize:normalize,canonical:canonical,encode:encode,decode:decode,id:id,selected:selected,passing:passing,key:key,parts:parts,questions:questions,record:record,MAX_MIXED:MAX_MIXED};
})(typeof globalThis!=="undefined"?globalThis:this);

;
/* Timed final assessment, stratified across the exact assigned module set. */
(function(){
 "use strict";
 var assignment,ident,mods,catalog,host,notify,bank,attempt=null,timer=null;
 var core=window.RCMCurriculum,EXAMS="rcm-custom-exams";
 function get(k){try{return JSON.parse(localStorage.getItem(k)||"{}")||{};}catch(e){return {};}}
 function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
 function eligible(){var p=get("rcm-cert-progress"),tm=get("rcm-cert-time");return mods.every(function(m){return core.passing(core.record(p,m),m)&&Number(core.record(tm,m))>=assignment.readMinutes[m.id]*60;});}
 function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var n=new Uint32Array(1);crypto.getRandomValues(n);var j=n[0]%(i+1),v=a[i];a[i]=a[j];a[j]=v;}return a;}
 function saved(){var r=get(EXAMS)[ident];return r&&grade(r).passed?r:null;}
 function grade(r){
   if(!r||!Array.isArray(r.answers))return {passed:false};
   var score=0,total=0,safe=true,seen=new Set(),counts={};
   for(var a of r.answers){var m=bank.modules.find(function(m){return m.id===a.module;}),q=m&&m.questions.find(function(q){return q.id===a.question;});if(!q||seen.has(a.module+":"+a.question))return {passed:false};seen.add(a.module+":"+a.question);counts[a.module]=(counts[a.module]||0)+1;total++;if(a.answer===q.correct)score++;else if(q.critical)safe=false;}
   var coverage=bank.modules.every(function(m){return counts[m.id]===Math.max(Math.min(assignment.perModule,m.questions.length),m.questions.filter(function(q){return q.critical;}).length)&&m.questions.filter(function(q){return q.critical;}).every(function(q){return seen.has(m.id+":"+q.id);});});
   return {passed:coverage&&total>0&&score>=Math.ceil(total*.8)&&safe,score:score,total:total};
 }
 function render(){
   if(attempt)return;
   var r=saved();
   if(r){host.innerHTML='<p class="cc-status">Custom final test passed: '+r.score+'/'+r.total+' ('+Math.round(r.score/r.total*100)+'%).</p><p class="cc-note">Saved on this browser. Minimum reading times and module quiz passes must also remain satisfied.</p>';return;}
   host.innerHTML='<p>'+assignment.perModule+' questions per selected module (or all available if fewer), plus any additional tagged safety-critical questions. Pass at 80% with all safety-critical answers correct. One minute per question. Only the first submission of each set counts; a retake draws a new set.</p><button type="button" id="cc-exam-start"'+(eligible()?'':' disabled')+'>Start custom final test</button>'+(eligible()?'':'<p class="cc-note">Complete every selected module’s reading time and quiz before starting.</p>');
   document.getElementById("cc-exam-start").onclick=start;
 }
 function start(){
   if(!eligible())return;
   var qs=[];bank.modules.forEach(function(m){var critical=m.questions.filter(function(q){return q.critical;}),others=shuffle(m.questions.filter(function(q){return !q.critical;})),take=Math.max(0,Math.min(assignment.perModule,m.questions.length)-critical.length);critical.concat(others.slice(0,take)).forEach(function(q){qs.push({module:m.id,q:q});});});
   qs=shuffle(qs);attempt={questions:qs,start:Date.now(),deadline:Date.now()+qs.length*60000};
   host.innerHTML='<p id="cc-exam-clock" role="timer" aria-live="off"></p><form id="cc-final-form">'+qs.map(function(x,i){return '<fieldset><legend>'+(i+1)+'. '+esc(x.q.stem)+'</legend>'+shuffle(x.q.options.map(function(v,j){return {v:v,j:j};})).map(function(o){return '<label><input type="radio" name="final-'+i+'" value="'+o.j+'"> '+esc(o.v)+'</label>';}).join('')+'</fieldset>';}).join('')+'<button type="submit">Submit final test</button></form><p class="cc-note">Reloading abandons this attempt. Leaving the page does not pause the clock.</p>';
   document.getElementById("cc-final-form").addEventListener("change",function(){if(attempt&&Date.now()>=attempt.deadline)finish();});
   document.getElementById("cc-final-form").onsubmit=function(e){e.preventDefault();finish();};tick();timer=setInterval(tick,1000);
 }
 function tick(){if(!attempt)return;var left=Math.max(0,Math.ceil((attempt.deadline-Date.now())/1000));document.getElementById("cc-exam-clock").textContent=Math.floor(left/60)+":"+String(left%60).padStart(2,"0")+" remaining";if(left<=0)finish();}
 function finish(){
   if(!attempt)return;
   clearInterval(timer);var now=Date.now(),r={answers:attempt.questions.map(function(x,i){var el=host.querySelector('input[name="final-'+i+'"]:checked');return {module:x.module,question:x.q.id,answer:el?Number(el.value):-1};}),minutes:Math.max(1,Math.min(attempt.questions.length,Math.ceil((now-attempt.start)/60000))),date:new Date().toISOString().slice(0,10)};
   var verdict=grade(r);r.score=verdict.score;r.total=verdict.total;r.passed=verdict.passed;
   if(r.passed){try{var all=get(EXAMS);all[ident]=r;localStorage.setItem(EXAMS,JSON.stringify(all));}catch(e){host.innerHTML='<p role="alert">Your test passed, but this browser cannot save the result. Enable browser storage and take a new test.</p>';attempt=null;return;}}
   var detail=attempt.questions.map(function(x,i){var a=r.answers[i];return '<li>'+esc(x.q.stem)+'<br><strong>'+(a.answer===x.q.correct?'Correct':'Incorrect or unanswered')+'</strong> · Correct answer: '+esc(x.q.options[x.q.correct])+'</li>';}).join('');
   attempt=null;host.innerHTML='<p class="'+(r.passed?'cc-status':'cc-error')+'">'+(r.passed?'Passed':'Not yet passed')+': '+r.score+'/'+r.total+' ('+Math.round(r.score/r.total*100)+'%). '+(!r.passed?'Reach 80% and answer every safety-critical question correctly.':'')+'</p><details><summary>Review answers</summary><ol>'+detail+'</ol></details>'+(!r.passed?'<button type="button" id="cc-exam-again">Draw a new test</button>':'');
   if(!r.passed)document.getElementById("cc-exam-again").onclick=render;else notify();
 }
 window.RCMCustomExam={init:async function(a,id,m,c,fn){assignment=a;ident=id;mods=m;catalog=c;notify=fn;host=document.getElementById("cc-exam");try{var sources={};await Promise.all(core.parts(a).filter(function(x){return x[1].length;}).map(async function(x){var response=await fetch(c.versions[x[0]].bank);if(!response.ok)throw Error("The custom final-test bank could not load. Reconnect and reload.");sources[x[0]]=await response.json();}));bank={modules:core.questions(a,c,sources)};render();window.addEventListener("rcm-curriculum-progress",render);}catch(e){host.innerHTML='<p class="cc-error" role="alert">'+esc(e.message)+'</p>';throw e;}},result:function(){return saved();}};
})();

;
/* Custom learning plans: shared assignments, device-local progress, existing certificate renderer. */
(async function(){
  "use strict";
  var core=window.RCMCurriculum, app=document.getElementById("cc-app"), KEY="rcm-custom-curriculum";
  function read(k,d){try{return JSON.parse(localStorage.getItem(k)||"null")||d;}catch(e){return d;}}
  function remember(a){try{localStorage.setItem(KEY,JSON.stringify(a));return true;}catch(e){return false;}}
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
  function modLabel(m){return m.no?esc(m.no.replace(/ (\S+)$/," · Module $1")):"Module "+Number(m.mid||m.id);}
  function dateLabel(s){return new Date(s+"T00:00:00Z").toLocaleDateString("en-US",{year:"numeric",month:"long",day:"numeric",timeZone:"UTC"});}
  function url(a){return new URL("/academy/custom-curriculum",location.origin).href+"#"+core.encode(a);}
  async function catalog(){
    var r=await fetch(document.getElementById("cc-catalog").dataset.src);
    if(!r.ok)throw Error("Could not load the Academy curriculum catalog. Please reconnect and try again.");
    var c=await r.json(),source=document.getElementById("cc-media");c.media={tracks:{}};
    if(source)try{var images=await fetch(source.dataset.src);if(images.ok)c.media=await images.json();}catch(e){}
    return c;
  }
  function mediaFor(c,track,id){var t=((c.media||{}).tracks||{})[track]||{};return id?(t.modules||{})[id]||{}:t;}
  function picture(src,hero){if(typeof src!=="string"||!/^\/images\/[a-zA-Z0-9_.\/-]+$/.test(src)||src.indexOf('..')>=0)return '';return '<img class="cc-image" src="'+esc(src)+'" alt="" width="640" height="360" loading="'+(hero?'eager':'lazy')+'" decoding="async"'+(hero?' fetchpriority="high"':'')+'>';}
  function duration(min){var h=Math.floor(min/60),m=min%60;return h?h+' h'+(m?' '+m+' min':''):m+' min';}
  function intro(kicker,title,lead,image,caption,extra){return '<header class="cc-intro"><div class="cc-hero-wash" aria-hidden="true"></div><div class="cc-hero-float" aria-hidden="true"><span>Learn</span><span>Modules</span><span>Read</span><span>Assess</span><span>Share</span><span>Complete</span></div><div class="cc-intro-copy"><a class="cc-breadcrumb" href="/academy/">Renal Care Academy</a><p class="cc-eyebrow">'+esc(kicker)+'</p><h1>'+esc(title)+'</h1><p class="cc-lead">'+esc(lead)+'</p><div class="cc-path" aria-label="Curriculum workflow"><span>Choose modules</span><span>Set requirements</span><span>Share with your team</span></div>'+(extra||'')+'</div><figure class="cc-intro-art">'+picture(image,true)+'<figcaption id="cc-track-caption">'+esc(caption)+'</figcaption></figure></header>';}
  document.addEventListener('error',function(e){if(e.target.tagName==='IMG'&&e.target.classList.contains('cc-image')){e.target.hidden=true;e.target.parentElement.classList.add('cc-image-unavailable');}},true);
  function error(message){app.innerHTML='<div class="cc-card"><h2>Unable to open curriculum</h2><p class="cc-error" role="alert">'+esc(message)+'</p><a href="/academy/custom-curriculum">Create a curriculum</a></div>';}
  // On modules: the current assignment is remembered only on this browser.
  if(!app){
    var a=read(KEY,null),match=location.pathname.match(/\/([^/]+)-(\d\d)-[^/]+/);
    if(!a||!match||!core.parts(a).length||!Object.prototype.hasOwnProperty.call(a.readMinutes||{},core.key(a,match[1],match[2])))return;
    var box=document.createElement("div");box.className="cc-return";box.innerHTML='<a href="'+esc(url(a))+'">Return to '+esc(a.title)+'</a><br><span id="cc-module-time"></span><br><small>Meet the automatic reading-time requirement and pass this module’s quiz, then return for your custom final test.</small>';
    var target=document.querySelector(".hero-meta")||document.querySelector("main");if(target)target.appendChild(box);
    function updateTime(){var n=Number(((read("rcm-cert-time",{})[match[1]]||{})[match[2]]))||0,min=(a.readMinutes||{})[core.key(a,match[1],match[2])];var el=box.querySelector("#cc-module-time");if(el)el.textContent=min?"Active study: "+Math.floor(n/60)+" / "+min+" minutes"+(n>=min*60?" · reading requirement met":" · required"):"Open your curriculum to view the automatic reading requirement.";}
    updateTime();setInterval(updateTime,5000);return;
  }
  window.addEventListener("hashchange",function(){location.reload();});
  try{
    var c=await catalog();
    if(!location.hash){builder(c);return;}
    var assignment=core.normalize(core.decode(location.hash.slice(1)),c), ident=await core.id(assignment), mods=core.selected(assignment,c), names=Array.from(new Set(mods.map(function(m){return m.trackName;}))),names=names.length>3?names.length+" Academy tracks":names.join(" + ");
    var stored=remember(assignment);
    document.title=assignment.title+" | Renal Care Academy";
    app.innerHTML=intro('Assigned learning · '+names,assignment.title,'Your selected modules, a clear study path, and a record of completion.',mediaFor(c,assignment.track).image||'/images/academy/landing/academy-team-teaching.webp',names)+`
      <section class="cc-assignment-meta">${assignment.assignedBy||assignment.facility?'<p>'+(assignment.assignedBy?'Assigned by <strong>'+esc(assignment.assignedBy)+'</strong>':'')+(assignment.facility?(assignment.assignedBy?' · ':'')+esc(assignment.facility):'')+'</p>':''}${assignment.completeBy?'<p class="cc-deadline">Complete by <strong>'+esc(dateLabel(assignment.completeBy))+'</strong><span>11:59 p.m., Philippine time</span></p><p id="cc-deadline-status" class="cc-note"></p>':''}</section>
      ${!stored?'<p class="cc-error" role="alert">Browser storage is unavailable. Your progress may not be saved.</p>':''}
      <section class="cc-card cc-learning-library"><div class="cc-library-heading"><div><p class="cc-eyebrow">Your learning path</p><h2>Your modules</h2></div><p id="cc-progress" class="cc-status" role="status"></p></div><ul id="cc-list" class="cc-modules cc-learning-grid"></ul><div class="cc-actions"><button id="cc-refresh" class="cc-secondary" type="button">Refresh progress</button><a class="cc-text-link" href="/academy/custom-curriculum">Create another curriculum</a></div>
      <details class="cc-details"><summary>Completion requirements and study records</summary><p>Meet each module’s automatic reading-time requirement, pass its self-assessment, then pass the custom timed final test. Existing passes in this browser count. This completes the selected curriculum, not the full Academy track.</p><p>Reading, scrolling and Listen playback count as active study time. Use the same browser and device throughout; Safari and an installed Home Screen app keep separate progress. Assignment details are supplied by the link creator and do not verify a supervisor’s identity or signature.</p><p class="cc-note">Curriculum version: ${ident.slice(0,12)}</p></details>
      <details class="cc-details"><summary>Back up or move your learning progress</summary><p class="cc-note">The backup contains module quiz results and study time from this browser. Restoring a backup does not verify who completed the assessments.</p><button type="button" id="cc-export" class="cc-secondary">Download progress backup</button><label class="cc-field">Restore progress backup<input id="cc-import" type="file" accept="application/json,.json"></label><p id="cc-backup-status" role="status"></p></details></section>
      <div class="cc-assessment-grid"><section class="cc-card"><p class="cc-eyebrow">Bring it together</p><h2>Custom final test</h2><div id="cc-exam"></div></section><section class="cc-card cc-certificate-card"><p class="cc-eyebrow">Your achievement</p><h2>Your certificate</h2><p>Complete the reading requirements, module quizzes and custom final test to unlock your certificate and module-results record.</p><p class="cc-note">Registration saves your name, curriculum details and results for QR verification. This is self-study completion; practical competency is assessed separately.</p><form id="custom-cert-form"></form><div id="custom-cert-result"></div></section></div>`;
    function refresh(){
      var due=document.getElementById("cc-deadline-status");if(due)due.textContent=new Date(Date.now()+8*3600000).toISOString().slice(0,10)>assignment.completeBy?"The assigned date has passed. You can continue; your certificate records the actual completion date.":"Complete your learning path by this date.";
      var p=read("rcm-cert-progress",{}),tm=read("rcm-cert-time",{}),mixed=!!assignment.extra,done=0;
      document.getElementById("cc-list").innerHTML=mods.map(function(m){
        var r=core.record(p,m),quizOK=core.passing(r,m),seconds=Number(core.record(tm,m))||0,required=assignment.readMinutes[m.id]*60,ok=quizOK&&seconds>=required,art=mediaFor(c,m.track,m.mid);if(ok)done++;
        return '<li class="cc-learning-tile'+(ok?' cc-complete':'')+'"><a class="cc-module-link" aria-label="'+modLabel(m)+': '+esc(m.title)+'" href="/academy/'+esc(m.href.replace(/\.html$/,""))+'"><span class="cc-module-art">'+picture(art.image,false)+'<span class="cc-module-number">'+modLabel(m)+'</span></span><span class="cc-module-body">'+(mixed?'<span class="cc-module-track">'+esc(m.trackName)+'</span>':'')+'<span class="cc-module-title">'+esc(m.title)+'</span>'+(art.description?'<span class="cc-module-description">'+esc(art.description)+'</span>':'')+'</span></a><div class="cc-module-progress"><div class="cc-progress-labels"><span class="'+(quizOK?'cc-status':'cc-note')+'">'+(quizOK?'Quiz passed · '+r.s+'/'+r.t:r?'Quiz not yet passed':'Quiz not taken')+'</span><span>'+Math.floor(seconds/60)+' / '+assignment.readMinutes[m.id]+' min</span></div><progress value="'+Math.min(seconds,required)+'" max="'+required+'" aria-label="'+modLabel(m)+' active reading time"></progress><span class="cc-note">'+(seconds>=required?'Reading requirement met':'Active reading required')+'</span></div></li>';
      }).join('');
      document.getElementById("cc-progress").textContent=done+' of '+mods.length+' modules complete';window.dispatchEvent(new Event("rcm-curriculum-progress"));
    }
    document.getElementById("cc-refresh").onclick=refresh;
    window.addEventListener("storage",refresh);document.addEventListener("visibilitychange",function(){if(!document.hidden)refresh();});
    document.getElementById("cc-export").onclick=function(){var blob=new Blob([JSON.stringify({v:1,progress:read("rcm-cert-progress",{}),time:read("rcm-cert-time",{})})],{type:"application/json"});download(URL.createObjectURL(blob),"academy-progress-backup.json",true);};
    document.getElementById("cc-import").onchange=async function(e){try{var f=e.target.files[0];if(!f)return;if(f.size>2000000)throw Error("Backup is too large.");var b=JSON.parse(await f.text());if(b.v!==1||!b.progress||!b.time)throw Error("Invalid progress backup.");var p=read("rcm-cert-progress",{}),tm=read("rcm-cert-time",{});Object.keys(c.tracks).forEach(function(id){var t=c.versions[c.tracks[id]],src=b.progress[id]||{};p[id]=p[id]||{};tm[id]=tm[id]||{};t.modules.forEach(function(m){var r=src[m.id],old=p[id][m.id];if(core.passing(r,m)&&/^\d{4}-\d{2}-\d{2}$/.test(r.d||"")&&(!core.passing(old,m)||r.s/r.t>old.s/old.t))p[id][m.id]={s:r.s,t:r.t,p:true,d:r.d};var sec=(b.time[id]||{})[m.id];if(Number.isInteger(sec)&&sec>=0&&sec<=6000000)tm[id][m.id]=Math.max(tm[id][m.id]||0,sec);});});localStorage.setItem("rcm-cert-progress",JSON.stringify(p));localStorage.setItem("rcm-cert-time",JSON.stringify(tm));document.getElementById("cc-backup-status").textContent="Progress restored.";refresh();}catch(err){document.getElementById("cc-backup-status").textContent=err.message;}};
    window.RCM_CUSTOM_CURRICULUM={track:assignment.track,title:assignment.title,assignedBy:assignment.assignedBy,facility:assignment.facility,id:ident,assignment:assignment,modules:mods.map(function(m){return [m.id,m.title,m.href,m.pass,m.track,m.mid];}),exam:function(){return window.RCMCustomExam&&window.RCMCustomExam.result();}};
    refresh();
    await window.RCMCustomExam.init(assignment,ident,mods,c,refresh);
    var script=document.createElement("script");script.src=document.getElementById("cc-certificate").dataset.src;script.onerror=function(){document.getElementById("custom-cert-result").textContent="Certificate tools could not load. Reconnect and reload this page.";};document.body.appendChild(script);
  }catch(e){error(e.message);}
  function download(href,name,revoke){var a=document.createElement("a");a.href=href;a.download=name;a.click();if(revoke)setTimeout(function(){URL.revokeObjectURL(href);},1000);}
  function plain(s){return String(s).normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().trim();}
  function builder(c){
    // The chooser for modules from other tracks follows the Academy's role groups; a track missing here is listed under "Other tracks".
    var GROUPS=[["For every team",["resuscitation-lab","disaster-preparedness"]],["Nurses",["nephrology-nursing","peritoneal-dialysis-nurse","pediatric-dialysis-nurse","transplant-nurse","dialysis-charge-nurse","dialysis-head-nurse","special-dialysis-nurse-roles","dialysis-nurse-assistant"]],["Physicians",["physician-on-duty","attending-nephrologist","attending-pediatric-nephrologist","nephrology-trainee","vascular-surgeon","dialysis-clinical-head"]],["Technicians",["hemodialysis-technician","water-treatment-technician","dialysis-biomedical-technician","dialyzer-reprocessing-technician"]],["Ancillary staff",["renal-dietitian","social-worker","occupational-physical-therapist","transplant-coordinator","medical-records-officer","dialysis-unit-support-staff"]],["Administrative staff",["dialysis-unit-manager","philhealth-claims","dialysis-unit-owner"]],["Patients and care partners",["patients-care-partners"]]];
    var initial=new URLSearchParams(location.search).get("track"), keys=Object.keys(c.tracks).sort(function(a,b){return c.versions[c.tracks[a]].name.localeCompare(c.versions[c.tracks[b]].name);});
    app.innerHTML=intro('For clinical heads and educators','Build a learning path for your team.','Choose the modules your learners need, then share one curriculum by link or QR code.','/images/academy/landing/academy-team-teaching.webp','Renal Care Academy · Custom curricula','<div class="cc-explainer-video">'+document.getElementById("cc-explainer-template").innerHTML+'</div>')+`
      <form id="cc-form" class="cc-builder cc-builder-layout"><aside class="cc-card cc-settings"><p class="cc-eyebrow">1 · Shape the curriculum</p><h2>Your curriculum</h2><label class="cc-field">Academy track<span class="cc-select-wrap"><select id="cc-track">${keys.map(function(k){return '<option value="'+esc(k)+'"'+(k===initial?' selected':'')+'>'+esc(c.versions[c.tracks[k]].name)+'</option>';}).join('')}</select></span></label><label class="cc-field">Curriculum title<input id="cc-title" maxlength="120" required></label><label class="cc-field">Assigned by (optional)<input id="cc-assigner" maxlength="80" placeholder="Clinical head, preceptor or educator" aria-describedby="cc-assigner-help"></label><p id="cc-assigner-help" class="cc-note">This name will appear as the certificate signatory, with a blank line for their signature. Leave blank to omit the signature field.</p><label class="cc-field">Facility (optional)<input id="cc-facility" maxlength="100" placeholder="Hospital or dialysis center"></label><div class="cc-settings-rule"></div><div class="cc-date-setting"><label class="cc-field cc-date-field">Complete by (optional)<input id="cc-complete-by" type="date"></label><p class="cc-note">Leave blank for no deadline. Dates use Philippine time.</p></div><label class="cc-field">Final-test questions per selected module<span class="cc-select-wrap"><select id="cc-per"><option value="3">3 questions per module</option><option value="1">1 question per module</option><option value="2">2 questions per module</option><option value="4">4 questions per module</option><option value="5">5 questions per module</option></select></span></label><details class="cc-details"><summary>How completion works</summary><p>Every selected module requires its automatic minimum study time and a quiz pass, followed by a custom final test. Existing quiz passes in the learner’s browser count.</p><p>The final test draws only from selected modules, includes every tagged safety-critical question, and allows one minute per question. Pass at 80% with every safety-critical answer correct. Modules with smaller banks use all available questions.</p><p>Reading time is calculated from English learning-content words at 238 words per minute, plus 15 seconds per instructional image, rounded up to a minute. The image allowance is a site policy estimate. Quizzes, navigation, references and duplicate translations are excluded.</p><p>Optional deadlines end at 11:59 p.m., Philippine time. Learners can continue afterward; the record shows the deadline and actual completion date. Practical competency sign-off remains separate.</p></details></aside>
      <section class="cc-card cc-library"><div class="cc-library-heading"><div><p class="cc-eyebrow">2 · Choose the learning</p><h2>Choose your modules</h2><p id="cc-library-track" class="cc-note"></p></div></div><div class="cc-selection-toolbar"><p>Choose at least 5 modules. Tap a card to add it to your curriculum.</p><div class="cc-actions"><button type="button" id="cc-all" class="cc-secondary">Select all</button><button type="button" id="cc-none" class="cc-secondary">Clear selection</button><button type="button" id="cc-more-jump" class="cc-secondary">Add from other tracks</button></div></div><ul id="cc-options" class="cc-modules cc-picker"></ul>
      <div class="cc-more"><h3 id="cc-more-title" tabindex="-1">Add modules from other tracks</h3><p class="cc-note">Optional. Any Academy module can join this curriculum, up to ${core.MAX_MIXED} modules in all. Each one keeps its own quiz and minimum study time.</p>
      <div class="cc-added" id="cc-added" hidden><p class="cc-added-title">Added from other tracks</p><ul id="cc-added-list"></ul></div>
      <div class="cc-more-tools"><label class="cc-field">Show modules from<span class="cc-select-wrap"><select id="cc-more-track"></select></span></label><label class="cc-field">Or search every track<input id="cc-more-search" type="search" autocomplete="off" placeholder="Try: potassium, fall, water"></label></div>
      <div id="cc-more-suggest" class="cc-suggest"></div><p id="cc-more-status" class="cc-more-status" role="status"></p><ul id="cc-more-options" class="cc-modules cc-picker" aria-labelledby="cc-more-title"></ul><button type="button" id="cc-more-all" class="cc-secondary" hidden>Show all matches</button></div></section>
      <div class="cc-compose-footer"><div><p class="cc-eyebrow">Ready to share</p><p id="cc-selected" role="status">Choose at least 5 modules</p></div><button id="cc-generate" type="submit" disabled>Generate curriculum link and QR</button><p id="cc-form-error" class="cc-error" role="alert"></p></div></form>
      <section id="cc-share" class="cc-card cc-share-card" hidden><div><p class="cc-eyebrow">3 · Share with your learners</p><h2>Your curriculum is ready</h2><p id="cc-share-summary"></p><label class="cc-field">Curriculum link<textarea id="cc-link" readonly></textarea></label><div class="cc-actions"><button id="cc-copy" type="button">Copy link</button><button id="cc-native-share" class="cc-secondary" type="button">Share</button><a id="cc-open" class="cc-text-link">Open curriculum</a></div><p class="cc-note">The link contains the curriculum details above. Enter learner names separately at completion. Editing the selection creates a different link; generating one does not create a staff roster.</p><p id="cc-share-status" role="status"></p></div><div class="cc-qr-panel"><img id="cc-qr" class="cc-qr" alt="QR code opening this custom curriculum"><p>The QR opens the same curriculum as the link.</p><button id="cc-download-qr" class="cc-secondary" type="button">Download QR code</button></div></section>`;
    var sel=document.getElementById("cc-track"),form=document.getElementById("cc-form"),share=document.getElementById("cc-share");
    // Modules from other tracks: {track: Set of module ids}. Kept apart from the chosen track's own checkboxes.
    var added={},shownAll=false,more=document.getElementById("cc-more-track"),find=document.getElementById("cc-more-search");
    function current(k){return c.versions[c.tracks[k]];}
    function moduleOf(k,id){return current(k).modules.find(function(m){return m.id===id;});}
    function extras(){var out=[];keys.forEach(function(k){if(added[k])current(k).modules.forEach(function(m){if(added[k].has(m.id))out.push({track:k,m:m});});});return out;}
    function count(){
      var own=Array.from(form.querySelectorAll('input[name=module]:checked'),function(x){return moduleOf(sel.value,x.value);}),plus=extras(),n=own.length+plus.length,total=own.concat(plus.map(function(x){return x.m;})).reduce(function(t,m){return t+m.minutes;},0),over=plus.length&&n>core.MAX_MIXED;
      document.getElementById('cc-selected').textContent=n?n+' module'+(n===1?'':'s')+' selected'+(plus.length?' ('+plus.length+' from other tracks)':'')+' · '+duration(total)+' minimum study'+(n<5?' · Select '+(5-n)+' more':over?' · Remove '+(n-core.MAX_MIXED)+' to stay within '+core.MAX_MIXED:''):'Choose at least 5 modules';document.getElementById('cc-generate').disabled=n<5||!!over;
      document.getElementById('cc-added').hidden=!plus.length;
      document.getElementById('cc-added-list').innerHTML=plus.map(function(x){return '<li><span><strong>'+esc(x.m.title)+'</strong> '+esc(current(x.track).name)+'</span><button type="button" class="cc-secondary" data-track="'+esc(x.track)+'" data-id="'+x.m.id+'" aria-label="Remove '+esc(x.m.title)+'">Remove</button></li>';}).join('');
    }
    function card(name,k,m,checked,from){var art=mediaFor(c,k,m.id);return '<li><label class="cc-pick"><input type="checkbox" class="cc-pick-input" name="'+name+'" value="'+m.id+'" data-track="'+esc(k)+'"'+(checked?' checked':'')+' aria-label="'+(from?esc(current(k).name)+', ':'')+modLabel(m)+': '+esc(m.title)+'"><span class="cc-module-art">'+picture(art.image,false)+'<span class="cc-module-number">'+modLabel(m)+'</span></span><span class="cc-module-body">'+(from?'<span class="cc-module-track">'+esc(current(k).name)+'</span>':'')+'<span class="cc-module-title">'+esc(m.title)+'</span>'+(art.description?'<span class="cc-module-description">'+esc(art.description)+'</span>':'')+'<span class="cc-module-time">'+m.minutes+' min minimum study</span></span></label></li>';}
    function suggested(){
      if(sel.value==="patients-care-partners")return [];
      var group=GROUPS.find(function(g){return g[1].indexOf(sel.value)>=0;});
      return GROUPS[0][1].concat(group?group[1]:[]).filter(function(k,i,a){return k!==sel.value&&c.tracks[k]&&a.indexOf(k)===i;}).slice(0,6);
    }
    function chooser(){
      var listed=[];
      more.innerHTML='<option value="">Choose a track</option>'+GROUPS.map(function(g){var ks=g[1].filter(function(k){return c.tracks[k];});listed=listed.concat(ks);return [g[0],ks];}).concat([["Other tracks",keys.filter(function(k){return listed.indexOf(k)<0;})]]).map(function(g){var ks=g[1].filter(function(k){return k!==sel.value;});return ks.length?'<optgroup label="'+esc(g[0])+'">'+ks.map(function(k){return '<option value="'+esc(k)+'">'+esc(current(k).name)+' ('+current(k).modules.length+')</option>';}).join('')+'</optgroup>':'';}).join('');
      var s=suggested();document.getElementById("cc-more-suggest").innerHTML=s.length?'<span>Suggested</span>'+s.map(function(k){return '<button type="button" class="cc-secondary" aria-pressed="false" data-track="'+esc(k)+'">'+esc(current(k).name)+'</button>';}).join(''):'';
      more.value=s[0]||"";
    }
    function browse(){
      var words=plain(find.value).split(/\s+/).filter(Boolean),k=more.value,hits=[],status=document.getElementById("cc-more-status"),all=document.getElementById("cc-more-all");
      if(words.length)keys.forEach(function(t){if(t!==sel.value)current(t).modules.forEach(function(m){var title=plain(m.title),text=title+' '+plain(current(t).name+' '+(mediaFor(c,t,m.id).description||''));if(words.every(function(w){return text.indexOf(w)>=0;}))hits.push({track:t,m:m,rank:words.every(function(w){return title.indexOf(w)>=0;})?0:1});});});
      else if(k)hits=current(k).modules.map(function(m){return {track:k,m:m};});
      hits.sort(function(a,b){return (a.rank||0)-(b.rank||0);});
      var show=words.length&&!shownAll?hits.slice(0,24):hits;
      status.textContent=words.length?(hits.length?hits.length+' module'+(hits.length===1?'':'s')+' in other tracks match “'+find.value.trim()+'”'+(show.length<hits.length?', first '+show.length+' shown':''):'No module in another track matches “'+find.value.trim()+'”. Try one shorter word.'):k?current(k).name+' · '+hits.length+' modules':'Choose a track above to see its modules.';
      all.hidden=show.length===hits.length;all.textContent='Show all '+hits.length+' matches';
      document.getElementById("cc-more-options").innerHTML=show.map(function(x){return card("extra",x.track,x.m,!!(added[x.track]&&added[x.track].has(x.m.id)),words.length>0);}).join('');
      document.querySelectorAll("#cc-more-suggest button").forEach(function(b){b.setAttribute("aria-pressed",String(!words.length&&b.dataset.track===k));});
    }
    function toggle(k,id,on){if(on)(added[k]=added[k]||new Set()).add(id);else if(added[k])added[k].delete(id);share.hidden=true;count();}
    function options(){
      var t=current(sel.value),trackArt=mediaFor(c,sel.value),mine=added[sel.value]||new Set();delete added[sel.value];document.getElementById('cc-title').value='Custom '+t.name+' Curriculum';document.getElementById('cc-library-track').textContent=t.name+' · '+t.modules.length+' modules';
      var image=document.querySelector('.cc-intro-art img');if(image&&trackArt.image){image.hidden=false;image.src=trackArt.image;}document.getElementById('cc-track-caption').textContent=t.name;
      document.getElementById('cc-options').innerHTML=t.modules.map(function(m){return card("module",sel.value,m,mine.has(m.id));}).join('');find.value='';chooser();browse();count();share.hidden=true;
    }
    sel.onchange=options;options();
    form.oninput=function(e){if(e.target===find||e.target===more)return;if(e.target.name==="extra"){toggle(e.target.dataset.track,e.target.value,e.target.checked);return;}share.hidden=true;count();};
    more.onchange=function(){find.value='';browse();};
    find.oninput=function(){shownAll=false;clearTimeout(find.wait);find.wait=setTimeout(browse,150);};
    find.onkeydown=function(e){if(e.key==="Enter"){e.preventDefault();clearTimeout(find.wait);browse();}};
    document.getElementById("cc-more-jump").onclick=function(){var h=document.getElementById("cc-more-title");h.scrollIntoView({block:"start"});h.focus({preventScroll:true});};
    document.getElementById("cc-more-all").onclick=function(){shownAll=true;browse();};
    document.getElementById("cc-more-suggest").onclick=function(e){var b=e.target.closest("button");if(b){find.value='';more.value=b.dataset.track;browse();}};
    document.getElementById("cc-added-list").onclick=function(e){var b=e.target.closest("button");if(!b)return;toggle(b.dataset.track,b.dataset.id,false);browse();var next=document.querySelector("#cc-added-list button")||more;next.focus();};
    document.getElementById("cc-all").onclick=function(){form.querySelectorAll("input[name=module]").forEach(function(x){x.checked=true;});share.hidden=true;count();};
    document.getElementById("cc-none").onclick=function(){form.querySelectorAll("input[name=module]").forEach(function(x){x.checked=false;});added={};browse();share.hidden=true;count();};
    form.onsubmit=async function(e){e.preventDefault();var err=document.getElementById("cc-form-error");err.textContent="";try{var a=core.normalize({v:2,extra:Object.keys(added).map(function(k){return [c.tracks[k],Array.from(added[k])];}),catalog:c.tracks[sel.value],track:sel.value,modules:Array.from(form.querySelectorAll("input[name=module]:checked"),function(x){return x.value;}),perModule:Number(document.getElementById("cc-per").value),completeBy:document.getElementById("cc-complete-by").value,title:document.getElementById("cc-title").value,assignedBy:document.getElementById("cc-assigner").value,facility:document.getElementById("cc-facility").value},c),link=url(a);var qr=qrcode(0,"M");qr.addData(link);qr.make();var data=qr.createDataURL(5,20);document.getElementById("cc-qr").src=data;document.getElementById("cc-link").value=link;document.getElementById("cc-open").href=link;document.getElementById("cc-share-summary").textContent=a.title+" · "+core.selected(a,c).length+" modules"+(a.assignedBy?" · Assigned by "+a.assignedBy:"")+(a.completeBy?" · Complete by "+dateLabel(a.completeBy):"");share.hidden=false;document.getElementById("cc-share-status").textContent="";document.getElementById("cc-copy").onclick=async function(){try{await navigator.clipboard.writeText(link);document.getElementById("cc-share-status").textContent="Link copied.";}catch(e){document.getElementById("cc-link").select();document.getElementById("cc-share-status").textContent="Select and copy the link above.";}};document.getElementById("cc-native-share").hidden=!navigator.share;document.getElementById("cc-native-share").onclick=function(){navigator.share({title:a.title,url:link}).catch(function(){});};document.getElementById("cc-download-qr").onclick=function(){var im=new Image();im.onload=function(){var cv=document.createElement("canvas");cv.width=im.width;cv.height=im.height;cv.getContext("2d").drawImage(im,0,0);download(cv.toDataURL("image/png"),"custom-curriculum-qr.png");};im.src=data;};share.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"});}catch(ex){err.textContent=ex.message;}};
  }
})();
