#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreateTextRequest import CreateTextRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalBailingualCreateModel(AlipayModel):
    create_text_request: Optional[CreateTextRequest] = None
