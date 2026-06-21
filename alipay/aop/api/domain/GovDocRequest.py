#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GovDocRequest(AlipayModel):
    gov_doc_request: Optional[str] = None
    test: Optional[str] = None
