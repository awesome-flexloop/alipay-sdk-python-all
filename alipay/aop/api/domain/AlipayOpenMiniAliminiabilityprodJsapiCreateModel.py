#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ErrorCodeDTO import ErrorCodeDTO
from alipay.aop.api.domain.JsApiBaseDTO import JsApiBaseDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAliminiabilityprodJsapiCreateModel(AlipayModel):
    api_base_request: Optional[JsApiBaseDTO] = None
    api_error_code_request: Optional[List[ErrorCodeDTO]] = None
    in_param_requests: Optional[str] = None
    out_param_requests: Optional[str] = None
