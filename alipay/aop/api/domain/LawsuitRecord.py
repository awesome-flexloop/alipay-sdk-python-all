#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpInfo import EpInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LawsuitRecord(AlipayModel):
    ajlc_list: Optional[List[EpInfo]] = None
    bgt_list: Optional[List[EpInfo]] = None
    cpws_list: Optional[List[EpInfo]] = None
    fygg_list: Optional[List[EpInfo]] = None
    ktgg_list: Optional[List[EpInfo]] = None
    sxgg_list: Optional[List[EpInfo]] = None
    zxgg_list: Optional[List[EpInfo]] = None
