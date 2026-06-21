#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvVoucherVO(AlipayModel):
    available_cash: Optional[str] = None
    available_count: Optional[str] = None
    freeze_amount: Optional[str] = None
    freeze_cash: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_expired: Optional[str] = None
    gmt_extend: Optional[str] = None
    name: Optional[str] = None
    recycle_amount: Optional[str] = None
    redirect_url: Optional[str] = None
    status: Optional[str] = None
    total_amount: Optional[str] = None
    total_cash: Optional[str] = None
    total_count: Optional[str] = None
    transfer_amount: Optional[str] = None
    used_count: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_id: Optional[str] = None
