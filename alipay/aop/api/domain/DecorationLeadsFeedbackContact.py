#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DecorationLeadsFeedbackContact(AlipayModel):
    contact_result: Optional[str] = None
    contact_time: Optional[str] = None
    in_store: Optional[str] = None
    interest: Optional[str] = None
