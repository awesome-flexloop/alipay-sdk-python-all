#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserApplepayPbstatusQueryModel(AlipayModel):
    current_state: Optional[str] = None
    device_accept_language: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
    reference_identifier: Optional[str] = None
