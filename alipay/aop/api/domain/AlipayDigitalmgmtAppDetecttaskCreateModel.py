#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApmobileAppParam import ApmobileAppParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtAppDetecttaskCreateModel(AlipayModel):
    app_param: Optional[ApmobileAppParam] = None
    client_id: Optional[str] = None
    product_code: Optional[str] = None
    source: Optional[str] = None
    trace_id: Optional[str] = None
