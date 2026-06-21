#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignedFileInfoDTO(AlipayModel):
    e_signed_file_key: Optional[str] = None
    file_key: Optional[str] = None
