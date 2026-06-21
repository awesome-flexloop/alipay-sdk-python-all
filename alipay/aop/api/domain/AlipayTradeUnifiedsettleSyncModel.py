#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SettleInfo import SettleInfo
from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.domain.UnifiedSettleExtendParams import UnifiedSettleExtendParams
from alipay.aop.api.domain.UnifiedSettleRefundInfo import UnifiedSettleRefundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeUnifiedsettleSyncModel(AlipayModel):
    acquire_mode: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    extend_params: Optional[UnifiedSettleExtendParams] = None
    external_inst_biz_date: Optional[str] = None
    external_inst_channel: Optional[str] = None
    external_inst_create_date: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    refund_info: Optional[UnifiedSettleRefundInfo] = None
    request_type: Optional[str] = None
    settle_info: Optional[SettleInfo] = None
    sub_merchant: Optional[SubMerchant] = None
