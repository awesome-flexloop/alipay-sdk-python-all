#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpusPublishTaskResult(AlipayModel):
    corpus_type: Optional[str] = None
    create_time: Optional[str] = None
    process_success_count: Optional[str] = None
    process_total_count: Optional[str] = None
    publish_name: Optional[str] = None
    publish_type: Optional[str] = None
    task_status: Optional[str] = None
