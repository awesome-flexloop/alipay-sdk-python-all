#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GeographyInfo import GeographyInfo
from alipay.aop.api.domain.HosInfoInfo import HosInfoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtractItemScoreInfo(AlipayModel):
    city_info_list: Optional[List[GeographyInfo]] = None
    district_info_list: Optional[List[GeographyInfo]] = None
    hos_info_list: Optional[List[HosInfoInfo]] = None
    province_info_list: Optional[List[GeographyInfo]] = None
    univ_department_info_list: Optional[List[HosInfoInfo]] = None
