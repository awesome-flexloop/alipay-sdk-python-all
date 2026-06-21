#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertDocIDCard(AlipayModel):
    encoded_img_emblem: Optional[str] = None
    encoded_img_identity: Optional[str] = None
    expire_date: Optional[str] = None
    name: Optional[str] = None
    number: Optional[str] = None
