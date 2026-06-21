#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OppositeSubjectDTO(AlipayModel):
    memo: Optional[str] = None
    opposite_contact_addr: Optional[str] = None
    opposite_contact_email: Optional[str] = None
    opposite_contact_name: Optional[str] = None
    opposite_contact_phone: Optional[str] = None
    opposite_subject_name: Optional[str] = None
    opposite_uscc: Optional[str] = None
