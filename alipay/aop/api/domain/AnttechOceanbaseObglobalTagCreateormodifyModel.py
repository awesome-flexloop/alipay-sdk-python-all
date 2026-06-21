#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TagOperationRequest import TagOperationRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalTagCreateormodifyModel(AlipayModel):
    operate_tag_request: Optional[TagOperationRequest] = None
