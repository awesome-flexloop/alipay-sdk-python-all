#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FunctionAsyncConfig import FunctionAsyncConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Config(AlipayModel):
    async_config: Optional[FunctionAsyncConfig] = None
    async_enable: Optional[str] = None
    async_max_req_timeout: Optional[str] = None
    async_max_retry_time: Optional[str] = None
    max_concurrency: Optional[str] = None
    max_idle_timeout: Optional[str] = None
    max_req_timeout: Optional[str] = None
    max_retry_time: Optional[str] = None
