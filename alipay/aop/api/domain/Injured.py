#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Person import Person
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Injured(AlipayModel):
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    damage_type: Optional[str] = None
    injured_identity: Optional[str] = None
    medical_assessor: Optional[Person] = None
    medical_surveyor: Optional[Person] = None
    mobile_no: Optional[str] = None
