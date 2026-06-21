#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizfundSettleInfo import BizfundSettleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSaleModeInfo(AlipayModel):
    fund_custody_mode: Optional[str] = None
    overdue_refundable: Optional[str] = None
    overdue_refundable_need_confirm: Optional[str] = None
    payee_pid: Optional[str] = None
    refundable: Optional[str] = None
    refundable_need_confirm: Optional[str] = None
    sale_amount: Optional[str] = None
    settle_info: Optional[BizfundSettleInfo] = None
