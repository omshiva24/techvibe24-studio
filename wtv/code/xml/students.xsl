<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" indent="yes"/>
  <xsl:template match="/">
    <html>
      <body style="font-family: Arial">
        <h2>Students (sorted by CGPA)</h2>
        <table border="1" cellpadding="8">
          <tr style="background:#dbeafe">
            <th>ID</th><th>Name</th><th>Branch</th><th>CGPA</th><th>Skills</th>
          </tr>
          <xsl:for-each select="students/student">
            <xsl:sort select="cgpa" data-type="number" order="descending"/>
            <tr>
              <td><xsl:value-of select="@id"/></td>
              <td><xsl:value-of select="name"/></td>
              <td><xsl:value-of select="branch"/></td>
              <td>
                <xsl:if test="cgpa &gt;= 9">
                  <xsl:attribute name="style">color:green; font-weight:bold</xsl:attribute>
                </xsl:if>
                <xsl:value-of select="cgpa"/>
              </td>
              <td><xsl:value-of select="count(skill)"/></td>
            </tr>
          </xsl:for-each>
        </table>
      </body>
    </html>
  </xsl:template>
</xsl:stylesheet>
