#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EncryptRequest import EncryptRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceAuthtokenGenerateModel(AlipayModel):
    encrypt_request: Optional[EncryptRequest] = None
