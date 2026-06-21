#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContactModel import ContactModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAgentCreateModel(AlipayModel):
    account: Optional[str] = None
    contact_info: Optional[ContactModel] = None
    order_ticket: Optional[str] = None
    sign_mode: Optional[str] = None
