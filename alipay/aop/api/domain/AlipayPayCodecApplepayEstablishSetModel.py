#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EstablishFraudData import EstablishFraudData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayCodecApplepayEstablishSetModel(AlipayModel):
    apple_signature: Optional[str] = None
    barcode_encryption_cert_chain: Optional[str] = None
    device_signature_cert_chain: Optional[str] = None
    fraud_data: Optional[EstablishFraudData] = None
    provisioning_bundle_identifier: Optional[str] = None
