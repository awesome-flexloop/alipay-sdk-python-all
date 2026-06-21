#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertDocPassport(AlipayModel):
    encoded_img: Optional[str] = None
    expire_date: Optional[str] = None
    family_name: Optional[str] = None
    given_name: Optional[str] = None
    number: Optional[str] = None
