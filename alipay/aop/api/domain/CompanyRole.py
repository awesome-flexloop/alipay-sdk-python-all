#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpInfo import EpInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyRole(AlipayModel):
    ry_pos_fr_list: Optional[List[EpInfo]] = None
    ry_pos_sha_list: Optional[List[EpInfo]] = None
    share_holder_list: Optional[List[EpInfo]] = None
