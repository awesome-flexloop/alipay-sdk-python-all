#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessIndustryDTO import BusinessIndustryDTO
from alipay.aop.api.domain.PortraitInMallReqDTO import PortraitInMallReqDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceBusinessReportQueryModel(AlipayModel):
    brand_rank_industry_dto: Optional[List[BusinessIndustryDTO]] = None
    business_code: Optional[str] = None
    metric_keys: Optional[str] = None
    partner_id: Optional[str] = None
    portrait_in_mall_dto: Optional[PortraitInMallReqDTO] = None
    task_id: Optional[str] = None
