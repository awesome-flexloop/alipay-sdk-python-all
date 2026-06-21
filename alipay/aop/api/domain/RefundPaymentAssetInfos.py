#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundPaymentAssetInfos(AlipayModel):
    bank_inst_id: Optional[str] = None
    execute_time: Optional[str] = None
    origin_order_id: Optional[str] = None
    receiver_asset_code: Optional[str] = None
    receiver_asset_no: Optional[str] = None
    receiver_logon_id: Optional[str] = None
    refund_amount: Optional[str] = None
