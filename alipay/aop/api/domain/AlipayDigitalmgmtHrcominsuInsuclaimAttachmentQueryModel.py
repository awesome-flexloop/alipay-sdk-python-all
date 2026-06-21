#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrcominsuInsuclaimAttachmentQueryModel(AlipayModel):
    attachment_url: Optional[str] = None
    data_key: Optional[str] = None
