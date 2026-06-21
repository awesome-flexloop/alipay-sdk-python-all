#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseExternalaccountBindPreconsultModel(AlipayModel):
    account_id: Optional[str] = None
    account_name: Optional[str] = None
    entity_name: Optional[str] = None
    entity_type: Optional[str] = None
