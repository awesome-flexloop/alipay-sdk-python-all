#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ETCRefundItemDto import ETCRefundItemDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcSettlementRefundModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    out_order_id: Optional[str] = None
    out_request_no: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_item_list: Optional[List[ETCRefundItemDto]] = None
    refund_reason: Optional[str] = None
