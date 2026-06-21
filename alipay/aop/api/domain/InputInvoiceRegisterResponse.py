#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InputInvoiceRegisterResponse(AlipayModel):
    data: Optional[str] = None
    response_code: Optional[str] = None
    response_msg: Optional[str] = None
    succeeded: Optional[str] = None
