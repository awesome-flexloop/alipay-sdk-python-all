#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivePayAndPrepayReverseCancelOpenApiOrder import ActivePayAndPrepayReverseCancelOpenApiOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodPayandprepayreverseCancelModel(AlipayModel):
    active_pay_and_prepay_reverse_cancel_open_api_order: Optional[ActivePayAndPrepayReverseCancelOpenApiOrder] = None
