#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PBCScanParam import PBCScanParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskSanctionWatchlistCheckModel(AlipayModel):
    pbc_scan_params: Optional[List[PBCScanParam]] = None
