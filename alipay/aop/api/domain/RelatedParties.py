#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RelatedParties(AlipayModel):
    related_party_cert_no: Optional[str] = None
    related_party_cert_type: Optional[str] = None
    related_party_name: Optional[str] = None
    related_party_type: Optional[str] = None
