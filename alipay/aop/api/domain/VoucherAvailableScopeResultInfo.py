#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherAvailableGeographyScopeResultInfo import VoucherAvailableGeographyScopeResultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherAvailableScopeResultInfo(AlipayModel):
    voucher_available_geography_scope_result_info: Optional[VoucherAvailableGeographyScopeResultInfo] = None
