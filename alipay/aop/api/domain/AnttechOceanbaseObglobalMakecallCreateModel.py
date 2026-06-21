#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MakeCallRequest import MakeCallRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalMakecallCreateModel(AlipayModel):
    make_call_request: Optional[MakeCallRequest] = None
