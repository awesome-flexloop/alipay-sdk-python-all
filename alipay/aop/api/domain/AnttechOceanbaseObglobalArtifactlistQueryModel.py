#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.QueryObArtifactListRequest import QueryObArtifactListRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalArtifactlistQueryModel(AlipayModel):
    query_ob_artifact_list_request: Optional[QueryObArtifactListRequest] = None
