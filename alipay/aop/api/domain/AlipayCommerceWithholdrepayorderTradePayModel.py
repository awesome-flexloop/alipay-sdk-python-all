#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementParams import AgreementParams
from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.GoodsDetail import GoodsDetail
from alipay.aop.api.domain.IndustryPayParams import IndustryPayParams
from alipay.aop.api.domain.IndustryPromoParam import IndustryPromoParam
from alipay.aop.api.domain.IndustryWithholdPlanDTO import IndustryWithholdPlanDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceWithholdrepayorderTradePayModel(AlipayModel):
    agreement_params: Optional[AgreementParams] = None
    extend_params: Optional[ExtendParams] = None
    goods_detail: Optional[GoodsDetail] = None
    out_trade_no: Optional[str] = None
    pay_params: Optional[IndustryPayParams] = None
    product_code: Optional[str] = None
    promo_params: Optional[IndustryPromoParam] = None
    query_options: Optional[str] = None
    repay_plan: Optional[List[IndustryWithholdPlanDTO]] = None
    seller_id: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
