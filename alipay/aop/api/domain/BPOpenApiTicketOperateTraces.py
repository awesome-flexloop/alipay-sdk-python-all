#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BPOpenApiTicketOperateTrace import BPOpenApiTicketOperateTrace
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiTicketOperateTraces(AlipayModel):
    operate_traces: Optional[List[BPOpenApiTicketOperateTrace]] = None
