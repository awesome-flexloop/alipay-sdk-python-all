#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PaymentApplyQueryOrder import PaymentApplyQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoicebillQueryModel(AlipayModel):
    payment_apply_query_order: Optional[PaymentApplyQueryOrder] = None
