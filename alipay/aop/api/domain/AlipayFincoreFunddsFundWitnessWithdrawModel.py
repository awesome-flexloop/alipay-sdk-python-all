#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TradeDetailInfoDTO import TradeDetailInfoDTO
from alipay.aop.api.domain.WithdrawClauseDetailDTO import WithdrawClauseDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreFunddsFundWitnessWithdrawModel(AlipayModel):
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
    sharding_id: Optional[str] = None
    trade_detail_info_list: Optional[List[TradeDetailInfoDTO]] = None
    withdraw_clause_detail: Optional[WithdrawClauseDetailDTO] = None
