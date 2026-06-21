#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalArtifactQueryModel(AlipayModel):
    query_artifact_project_names_request: Optional[str] = None
