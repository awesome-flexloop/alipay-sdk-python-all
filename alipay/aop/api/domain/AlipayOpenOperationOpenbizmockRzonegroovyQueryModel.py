#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AgreementParams import AgreementParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockRzonegroovyQueryModel(AlipayModel):
    agreement_params: Optional[AgreementParams] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
