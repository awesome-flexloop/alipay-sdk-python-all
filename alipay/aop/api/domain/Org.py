#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Org(AlipayModel):
    org_id_number: Optional[str] = None
    org_id_type: Optional[str] = None
    org_legal_id_number: Optional[str] = None
    org_legal_id_type: Optional[str] = None
    org_legal_name: Optional[str] = None
    org_name: Optional[str] = None
    third_party_user_id: Optional[str] = None
