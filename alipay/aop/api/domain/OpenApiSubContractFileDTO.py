#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenApiPersonSaDTO import OpenApiPersonSaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiSubContractFileDTO(AlipayModel):
    attachment_file_name: Optional[str] = None
    attachment_path: Optional[str] = None
    attachment_url: Optional[str] = None
    confirm_date: Optional[str] = None
    confirmer: Optional[OpenApiPersonSaDTO] = None
    file_version: Optional[str] = None
    sub_contract_code: Optional[str] = None
    sub_contract_name: Optional[str] = None
    sub_contract_status: Optional[str] = None
    submitter: Optional[OpenApiPersonSaDTO] = None
    up_load_time: Optional[str] = None
