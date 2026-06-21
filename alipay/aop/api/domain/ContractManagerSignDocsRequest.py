#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractManagerSignDocsRequest(AlipayModel):
    file_id: Optional[str] = None
    file_name: Optional[str] = None
    total_page: Optional[str] = None
