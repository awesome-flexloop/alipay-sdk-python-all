#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SingleResultDTO import SingleResultDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchResultDTO(AlipayModel):
    all_succeeded: Optional[str] = None
    result_list: Optional[List[SingleResultDTO]] = None
