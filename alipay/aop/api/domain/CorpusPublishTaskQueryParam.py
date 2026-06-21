#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpusPublishTaskQueryParam(AlipayModel):
    corpus_type: Optional[str] = None
    publish_type: Optional[str] = None
    status: Optional[str] = None
