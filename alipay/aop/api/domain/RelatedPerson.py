#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RelatedPerson(AlipayModel):
    age: Optional[str] = None
    birthday: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    email: Optional[str] = None
    gender: Optional[str] = None
    join_social_security: Optional[str] = None
    name: Optional[str] = None
    person_type: Optional[str] = None
    phone: Optional[str] = None
    relation_to_holder: Optional[str] = None
