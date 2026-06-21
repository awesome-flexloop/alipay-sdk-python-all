#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinMortgagePreApproveFile(AlipayModel):
    file_path: Optional[str] = None
    tag: Optional[str] = None
    transfer_version: Optional[str] = None
    type: Optional[str] = None
