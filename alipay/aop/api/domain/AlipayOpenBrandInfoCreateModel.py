#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandTrademarkInfoOpenApi import BrandTrademarkInfoOpenApi
from alipay.aop.api.domain.UnStandardBrandAddInfoOpenApi import UnStandardBrandAddInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBrandInfoCreateModel(AlipayModel):
    brand_chs_name: Optional[str] = None
    brand_eng_name: Optional[str] = None
    brand_id: Optional[str] = None
    brand_story: Optional[str] = None
    brand_trademark_infos: Optional[List[BrandTrademarkInfoOpenApi]] = None
    logo_url: Optional[str] = None
    owner_name: Optional[str] = None
    standard: Optional[str] = None
    unstandard_brand_info: Optional[UnStandardBrandAddInfoOpenApi] = None
