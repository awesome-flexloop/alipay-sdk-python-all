#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PrintMessageVO import PrintMessageVO
from alipay.aop.api.domain.ServiceModelContext import ServiceModelContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotPrintmodelPrintSendModel(AlipayModel):
    context: Optional[ServiceModelContext] = None
    print_message: Optional[PrintMessageVO] = None
