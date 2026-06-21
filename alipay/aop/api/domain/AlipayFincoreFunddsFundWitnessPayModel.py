#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaymentClauseDetailDTO import PaymentClauseDetailDTO
from alipay.aop.api.domain.TradeDetailInfoDTO import TradeDetailInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreFunddsFundWitnessPayModel(AlipayModel):
    out_request_no: Optional[str] = None
    payment_clause_detail_list: Optional[List[PaymentClauseDetailDTO]] = None
    product_code: Optional[str] = None
    sharding_id: Optional[str] = None
    trade_detail_info_list: Optional[List[TradeDetailInfoDTO]] = None
