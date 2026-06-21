#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WriteoffOrderParam import WriteoffOrderParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditGuaranteeWriteoffPayModel(AlipayModel):
    actual_amount: Optional[str] = None
    actual_amount_currency: Optional[str] = None
    apply_amount: Optional[str] = None
    apply_amount_currency: Optional[str] = None
    channel: Optional[str] = None
    seller_login_id: Optional[str] = None
    site: Optional[str] = None
    writeoff_apply_no: Optional[str] = None
    writeoff_order_param_list: Optional[List[WriteoffOrderParam]] = None
