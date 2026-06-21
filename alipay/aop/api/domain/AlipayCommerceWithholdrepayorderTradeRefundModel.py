#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.OpenApiRoyaltyDetailInfoPojo import OpenApiRoyaltyDetailInfoPojo
from alipay.aop.api.domain.RefundGoodsDetail import RefundGoodsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWithholdrepayorderTradeRefundModel(AlipayModel):
    goods_detail: Optional[GoodsDetail] = None
    operator_id: Optional[str] = None
    org_pid: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    query_options: Optional[str] = None
    refund_advance_account: Optional[str] = None
    refund_advance_account_type: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_currency: Optional[str] = None
    refund_goods_detail: Optional[RefundGoodsDetail] = None
    refund_reason: Optional[str] = None
    refund_royalty_parameters: Optional[OpenApiRoyaltyDetailInfoPojo] = None
    refund_trans_out: Optional[str] = None
    refund_trans_out_type: Optional[str] = None
    related_settle_confirm_no: Optional[str] = None
    store_id: Optional[str] = None
    terminal_id: Optional[str] = None
    trade_no: Optional[str] = None
