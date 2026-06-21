#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpInfo import EpInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyInfo(AlipayModel):
    alter_list: Optional[List[EpInfo]] = None
    basic_info: Optional[EpInfo] = None
    case_info_list: Optional[List[EpInfo]] = None
    entinv_list: Optional[List[EpInfo]] = None
    fr_position_list: Optional[List[EpInfo]] = None
    frinv_list: Optional[List[EpInfo]] = None
    person_list: Optional[List[EpInfo]] = None
    share_holder_list: Optional[List[EpInfo]] = None
