#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollectionFileDTO(AlipayModel):
    file_addr: Optional[str] = None
    file_id: Optional[str] = None
    file_should_save: Optional[str] = None
    name: Optional[str] = None
    operator: Optional[str] = None
    prove_type: Optional[str] = None
    source_sys: Optional[str] = None
    tenant: Optional[str] = None
    upload_time: Optional[str] = None
