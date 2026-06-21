#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WriteOffProcessOrderOpenApiDTO import WriteOffProcessOrderOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodWriteofforderVerifyModel(AlipayModel):
    write_off_process_order: Optional[WriteOffProcessOrderOpenApiDTO] = None
