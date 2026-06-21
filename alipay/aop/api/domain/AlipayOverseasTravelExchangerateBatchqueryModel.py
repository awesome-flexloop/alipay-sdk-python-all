#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelExchangerateBatchqueryModel(AlipayModel):
    currencies: Optional[str] = None
    extend_param: Optional[str] = None
    user_id: Optional[str] = None
