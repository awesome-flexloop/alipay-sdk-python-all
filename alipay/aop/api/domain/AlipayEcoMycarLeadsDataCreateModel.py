#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LeadsCarInfo import LeadsCarInfo
from alipay.aop.api.domain.LeadsMerchantInfo import LeadsMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarLeadsDataCreateModel(AlipayModel):
    alipay_account: Optional[str] = None
    leads_car: Optional[LeadsCarInfo] = None
    leads_city_code: Optional[str] = None
    leads_merchants: Optional[List[LeadsMerchantInfo]] = None
    leads_source: Optional[str] = None
    mobile_no: Optional[str] = None
    open_id: Optional[str] = None
    out_leads_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
