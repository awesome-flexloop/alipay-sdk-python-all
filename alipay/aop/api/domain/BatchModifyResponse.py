#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BatchResultDTO import BatchResultDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchModifyResponse(AlipayModel):
    data: Optional[BatchResultDTO] = None
    response_code: Optional[str] = None
    response_msg: Optional[str] = None
    succeeded: Optional[str] = None
