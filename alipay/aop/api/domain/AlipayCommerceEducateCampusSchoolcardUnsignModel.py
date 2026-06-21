#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCampusSchoolcardUnsignModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    school_id: Optional[str] = None
    student_id: Optional[str] = None
