#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreateContactRequest(AlipayModel):
    email: Optional[str] = None
    id: Optional[str] = None
    job_title: Optional[str] = None
    name: Optional[str] = None
    operator: Optional[str] = None
    phone_number: Optional[str] = None
    role_id: Optional[str] = None
    role_type: Optional[str] = None
