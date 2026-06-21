#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayApplepayTransactionBatchqueryModel(AlipayModel):
    authorization: Optional[str] = None
    device_identifier: Optional[str] = None
    provisioning_bundle_identifier: Optional[str] = None
    tag: Optional[str] = None
