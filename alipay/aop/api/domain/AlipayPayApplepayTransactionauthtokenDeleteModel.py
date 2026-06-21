#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayApplepayTransactionauthtokenDeleteModel(AlipayModel):
    device_identifier: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
    provisioning_bundle_identifiers: Optional[str] = None
    push_token: Optional[str] = None
    reference_identifier: Optional[str] = None
    reference_open_id: Optional[str] = None
