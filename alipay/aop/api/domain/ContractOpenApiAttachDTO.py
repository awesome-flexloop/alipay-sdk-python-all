#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractOpenApiAttachDTO(AlipayModel):
    file_location: Optional[str] = None
    file_name: Optional[str] = None
    file_version: Optional[str] = None
    pdf_file_location: Optional[str] = None
