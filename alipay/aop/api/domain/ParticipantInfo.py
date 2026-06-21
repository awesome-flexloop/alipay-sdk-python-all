#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParticipantInfo(AlipayModel):
    contact_address: Optional[str] = None
    current_school: Optional[str] = None
    e_mail: Optional[str] = None
    id_number: Optional[str] = None
    id_type: Optional[str] = None
    name: Optional[str] = None
    photo: Optional[str] = None
    sex: Optional[str] = None
    tel_number: Optional[str] = None
