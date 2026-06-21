#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AgreementParams import AgreementParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeThirdPartyPayModel(AlipayModel):
    agreement_params: Optional[AgreementParams] = None
    extend_params: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    partner_id: Optional[str] = None
    product_code: Optional[str] = None
    secondary_merchant_no: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
