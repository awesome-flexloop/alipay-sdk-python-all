#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmepAnnualReportBasicInfo import ZmepAnnualReportBasicInfo
from alipay.aop.api.domain.ZmepAnnualReportInvestInfo import ZmepAnnualReportInvestInfo
from alipay.aop.api.domain.ZmepAnnualReportShareholderInfo import ZmepAnnualReportShareholderInfo
from alipay.aop.api.domain.ZmepAnnualReportWebsiteInfo import ZmepAnnualReportWebsiteInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepAnnualReportInfo(AlipayModel):
    basic_info: Optional[ZmepAnnualReportBasicInfo] = None
    invest_list: Optional[ZmepAnnualReportInvestInfo] = None
    public_date: Optional[str] = None
    report_year: Optional[str] = None
    shareholder_list: Optional[List[ZmepAnnualReportShareholderInfo]] = None
    website_list: Optional[List[ZmepAnnualReportWebsiteInfo]] = None
